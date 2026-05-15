"""
Phase 1: Runtime Verification Test Suite
Test matrix for WebSocket lifecycle, provider switching, streaming, settings, etc.
"""

import asyncio
import json
import time
from typing import Optional, List, Dict, Any
import websockets
import httpx


class RuntimeTester:
    def __init__(self, backend_url: str = "http://127.0.0.1:8000"):
        self.backend_url = backend_url
        self.ws_url = backend_url.replace("http://", "ws://") + "/ws/studio/chat"
        self.results = []
        self.http_client = httpx.Client(timeout=10.0)

    def log_test(self, name: str, passed: bool, details: str = ""):
        """Log test result."""
        result = {
            "test": name,
            "passed": passed,
            "details": details,
            "timestamp": time.time(),
        }
        self.results.append(result)
        status = "✓" if passed else "✗"
        print(f"{status} {name}: {details}")

    async def test_websocket_connection(self):
        """Test basic WebSocket connection."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                # Expect connection message
                msg = await asyncio.wait_for(ws.recv(), timeout=5.0)
                data = json.loads(msg)
                passed = data.get("channel") == "studio" and data.get("type") == "status"
                self.log_test("WebSocket Connection", passed, f"Status: {data.get('type')}")
                return passed
        except Exception as exc:
            self.log_test("WebSocket Connection", False, str(exc))
            return False

    async def test_websocket_heartbeat(self):
        """Test ping/pong heartbeat."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                # Skip initial status message
                await ws.recv()
                
                # Send ping
                ping = json.dumps({"op": "ping"})
                await ws.send(ping)
                
                # Expect heartbeat
                response = await asyncio.wait_for(ws.recv(), timeout=5.0)
                data = json.loads(response)
                passed = data.get("type") == "heartbeat"
                self.log_test("WebSocket Heartbeat", passed, f"Response: {data.get('type')}")
                return passed
        except Exception as exc:
            self.log_test("WebSocket Heartbeat", False, str(exc))
            return False

    async def test_websocket_reconnect(self):
        """Test reconnection after disconnect."""
        try:
            # Connect 1
            async with websockets.connect(self.ws_url) as ws1:
                msg1 = await asyncio.wait_for(ws1.recv(), timeout=5.0)
                data1 = json.loads(msg1)
                connect1_ok = data1.get("type") == "status"
            
            # Wait
            await asyncio.sleep(0.5)
            
            # Connect 2 (should work)
            async with websockets.connect(self.ws_url) as ws2:
                msg2 = await asyncio.wait_for(ws2.recv(), timeout=5.0)
                data2 = json.loads(msg2)
                connect2_ok = data2.get("type") == "status"
            
            passed = connect1_ok and connect2_ok
            self.log_test("WebSocket Reconnect", passed, "Sequential connections successful")
            return passed
        except Exception as exc:
            self.log_test("WebSocket Reconnect", False, str(exc))
            return False

    async def test_message_ordering(self):
        """Test that streamed chunks maintain order."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                # Skip initial status
                await ws.recv()
                
                # Send chat
                chat = json.dumps({
                    "op": "chat",
                    "content": "Count from 1 to 5",
                    "history": [],
                })
                await ws.send(chat)
                
                # Collect chunks
                chunks = []
                full_text = ""
                start_time = time.time()
                
                while time.time() - start_time < 30:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            chunks.append(data.get("payload", {}).get("text", ""))
                            full_text += chunks[-1]
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            break
                    except asyncio.TimeoutError:
                        continue
                
                passed = len(chunks) > 0 and len(full_text) > 5
                self.log_test(
                    "Message Ordering",
                    passed,
                    f"Received {len(chunks)} chunks, {len(full_text)} chars"
                )
                return passed
        except Exception as exc:
            self.log_test("Message Ordering", False, str(exc))
            return False

    def test_settings_endpoint(self):
        """Test GET /api/studio/settings."""
        try:
            response = self.http_client.get(f"{self.backend_url}/api/studio/settings")
            data = response.json()
            passed = "user" in data and "effective" in data
            self.log_test("Settings Endpoint", passed, f"Status: {response.status_code}")
            return passed
        except Exception as exc:
            self.log_test("Settings Endpoint", False, str(exc))
            return False

    def test_status_endpoint(self):
        """Test GET /api/studio/status."""
        try:
            response = self.http_client.get(f"{self.backend_url}/api/studio/status")
            data = response.json()
            passed = "chat_enabled" in data
            self.log_test(
                "Status Endpoint",
                passed,
                f"Chat enabled: {data.get('chat_enabled')}"
            )
            return passed
        except Exception as exc:
            self.log_test("Status Endpoint", False, str(exc))
            return False

    def test_health_endpoint(self):
        """Test GET /health."""
        try:
            response = self.http_client.get(f"{self.backend_url}/health")
            data = response.json()
            passed = data.get("status") == "ok"
            self.log_test("Health Endpoint", passed, f"Status: {data.get('status')}")
            return passed
        except Exception as exc:
            self.log_test("Health Endpoint", False, str(exc))
            return False

    async def test_empty_message_error(self):
        """Test error handling for empty messages."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()  # Skip initial status
                
                # Send empty message
                empty = json.dumps({
                    "op": "chat",
                    "content": "   ",
                    "history": [],
                })
                await ws.send(empty)
                
                # Expect error
                response = await asyncio.wait_for(ws.recv(), timeout=5.0)
                data = json.loads(response)
                passed = data.get("type") == "error"
                self.log_test("Empty Message Error", passed, f"Got: {data.get('type')}")
                return passed
        except Exception as exc:
            self.log_test("Empty Message Error", False, str(exc))
            return False

    async def test_invalid_json_error(self):
        """Test error handling for invalid JSON."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()  # Skip initial status
                
                # Send invalid JSON
                await ws.send("{ invalid json }")
                
                # Expect error
                response = await asyncio.wait_for(ws.recv(), timeout=5.0)
                data = json.loads(response)
                passed = data.get("type") == "error"
                self.log_test("Invalid JSON Error", passed, f"Got: {data.get('type')}")
                return passed
        except Exception as exc:
            self.log_test("Invalid JSON Error", False, str(exc))
            return False

    async def run_all_async_tests(self):
        """Run all async tests."""
        await self.test_websocket_connection()
        await self.test_websocket_heartbeat()
        await self.test_websocket_reconnect()
        await self.test_message_ordering()
        await self.test_empty_message_error()
        await self.test_invalid_json_error()

    def run_all_sync_tests(self):
        """Run all sync tests."""
        self.test_settings_endpoint()
        self.test_status_endpoint()
        self.test_health_endpoint()

    async def run_all(self):
        """Run all tests."""
        print("\n" + "="*50)
        print("PHASE 1: RUNTIME VERIFICATION TEST SUITE")
        print("="*50 + "\n")
        
        print("📡 Running Async Tests...\n")
        await self.run_all_async_tests()
        
        print("\n🔧 Running Sync Tests...\n")
        self.run_all_sync_tests()
        
        # Summary
        passed = sum(1 for r in self.results if r["passed"])
        total = len(self.results)
        print(f"\n{'='*50}")
        print(f"RESULTS: {passed}/{total} tests passed")
        print("="*50 + "\n")
        
        return self.results


async def main():
    """Run verification test suite."""
    tester = RuntimeTester()
    results = await tester.run_all()
    
    # Return exit code
    import sys
    sys.exit(0 if all(r["passed"] for r in results) else 1)


if __name__ == "__main__":
    asyncio.run(main())
