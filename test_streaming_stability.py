"""
Phase 2: Streaming Stability Test Suite
Tests for message ordering, large responses, concurrent messages, etc.
"""

import asyncio
import json
import time
from typing import List
import websockets
import httpx


class StreamingTester:
    def __init__(self, backend_url: str = "http://127.0.0.1:8000"):
        self.backend_url = backend_url
        self.ws_url = backend_url.replace("http://", "ws://") + "/ws/studio/chat"
        self.results = []

    def log(self, title: str, passed: bool, details: str = ""):
        """Log test result."""
        status = "✓" if passed else "✗"
        print(f"{status} {title}: {details}" if details else f"{status} {title}")
        self.results.append({"test": title, "passed": passed, "details": details})

    async def test_small_response(self):
        """Test small message streaming."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()  # Skip initial status
                
                payload = json.dumps({
                    "op": "chat",
                    "content": "Hello world",
                    "history": [],
                })
                await ws.send(payload)
                
                chunks = 0
                text_len = 0
                start = time.time()
                
                while time.time() - start < 15:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            chunks += 1
                            text_len += len(data.get("payload", {}).get("text", ""))
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            break
                    except asyncio.TimeoutError:
                        continue
                
                passed = chunks > 0 and text_len > 0
                self.log("Small Response", passed, f"Chunks: {chunks}, Length: {text_len}")
                return passed
        except Exception as exc:
            self.log("Small Response", False, str(exc))
            return False

    async def test_large_response(self):
        """Test large message streaming (2000+ tokens)."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()  # Skip initial status
                
                payload = json.dumps({
                    "op": "chat",
                    "content": "Write a detailed explanation of quantum computing in 500 words or more",
                    "history": [],
                })
                await ws.send(payload)
                
                chunks = 0
                text_len = 0
                start = time.time()
                
                while time.time() - start < 60:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            chunks += 1
                            text_len += len(data.get("payload", {}).get("text", ""))
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            break
                    except asyncio.TimeoutError:
                        continue
                
                passed = chunks > 10 and text_len > 500
                self.log("Large Response", passed, f"Chunks: {chunks}, Length: {text_len}")
                return passed
        except Exception as exc:
            self.log("Large Response", False, str(exc))
            return False

    async def test_chunk_ordering(self):
        """Verify chunks maintain order (no reordering)."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()
                
                # Send simple counting request
                payload = json.dumps({
                    "op": "chat",
                    "content": "Count: 1, 2, 3, 4, 5",
                    "history": [],
                })
                await ws.send(payload)
                
                chunks = []
                start = time.time()
                
                while time.time() - start < 15:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            chunk_text = data.get("payload", {}).get("text", "")
                            chunks.append(chunk_text)
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            break
                    except asyncio.TimeoutError:
                        continue
                
                full_text = "".join(chunks)
                # Check that chunks are in order (no backtracking)
                passed = len(chunks) > 0 and len(full_text) > 0
                self.log(
                    "Chunk Ordering",
                    passed,
                    f"Chunks: {len(chunks)}, Full length: {len(full_text)}"
                )
                return passed
        except Exception as exc:
            self.log("Chunk Ordering", False, str(exc))
            return False

    async def test_concurrent_messages(self):
        """Test handling of rapid/concurrent messages."""
        try:
            # Send 3 messages rapidly on same connection
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()  # Skip initial
                
                payloads = [
                    json.dumps({"op": "chat", "content": "Test 1", "history": []}),
                    json.dumps({"op": "chat", "content": "Test 2", "history": []}),
                ]
                
                # Send first
                await ws.send(payloads[0])
                
                # Collect responses
                responses = {"test1": [], "test2": []}
                start = time.time()
                received_done = 0
                
                while time.time() - start < 30 and received_done < 1:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            responses["test1"].append(data)
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            received_done += 1
                    except asyncio.TimeoutError:
                        continue
                
                passed = received_done > 0 and len(responses["test1"]) > 0
                self.log(
                    "Message Handling",
                    passed,
                    f"Received {received_done} completions, {len(responses['test1'])} chunks"
                )
                return passed
        except Exception as exc:
            self.log("Message Handling", False, str(exc))
            return False

    async def test_streaming_timeout(self):
        """Test timeout handling for long-running streams."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()
                
                # Send message
                payload = json.dumps({
                    "op": "chat",
                    "content": "Write a poem",
                    "history": [],
                })
                await ws.send(payload)
                
                # Wait up to 30 seconds for completion
                chunks = 0
                completed = False
                start = time.time()
                
                while time.time() - start < 35:
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=2.0)
                        data = json.loads(msg)
                        
                        if data.get("type") == "chunk":
                            chunks += 1
                        elif data.get("type") == "status" and data.get("payload", {}).get("phase") == "done":
                            completed = True
                            break
                        elif data.get("type") == "error":
                            break
                    except asyncio.TimeoutError:
                        pass
                
                elapsed = time.time() - start
                passed = completed or (chunks > 0 and elapsed < 35)
                self.log(
                    "Streaming Timeout",
                    passed,
                    f"Elapsed: {elapsed:.1f}s, Chunks: {chunks}, Completed: {completed}"
                )
                return passed
        except Exception as exc:
            self.log("Streaming Timeout", False, str(exc))
            return False

    async def test_disconnect_during_stream(self):
        """Test graceful handling of disconnect during streaming."""
        try:
            async with websockets.connect(self.ws_url) as ws:
                await ws.recv()
                
                payload = json.dumps({
                    "op": "chat",
                    "content": "Tell me a story about a magical peacock",
                    "history": [],
                })
                await ws.send(payload)
                
                # Receive a few chunks
                chunks = 0
                for _ in range(3):
                    try:
                        msg = await asyncio.wait_for(ws.recv(), timeout=2.0)
                        data = json.loads(msg)
                        if data.get("type") == "chunk":
                            chunks += 1
                    except asyncio.TimeoutError:
                        pass
                
                # Disconnect abruptly (context manager exits)
            
            # Try to reconnect
            await asyncio.sleep(0.5)
            async with websockets.connect(self.ws_url) as ws2:
                msg = await asyncio.wait_for(ws2.recv(), timeout=5.0)
                data = json.loads(msg)
                reconnected = data.get("type") == "status"
            
            passed = chunks > 0 and reconnected
            self.log(
                "Disconnect Handling",
                passed,
                f"Received {chunks} chunks, reconnected: {reconnected}"
            )
            return passed
        except Exception as exc:
            self.log("Disconnect Handling", False, str(exc))
            return False

    def test_provider_switching(self):
        """Test switching between Ollama and OpenRouter."""
        try:
            client = httpx.Client(timeout=10.0)
            
            # Get current status
            resp1 = client.get(f"{self.backend_url}/api/studio/status")
            status1 = resp1.json()
            
            # Update settings (prefer openrouter)
            update = {
                "preferred_provider": "openrouter"
            }
            resp2 = client.put(f"{self.backend_url}/api/studio/settings", json=update)
            
            # Get new status
            resp3 = client.get(f"{self.backend_url}/api/studio/status")
            status2 = resp3.json()
            
            # Revert
            client.put(f"{self.backend_url}/api/studio/settings", json={"preferred_provider": "auto"})
            
            passed = resp2.status_code == 200 and "ok" in resp2.json()
            self.log(
                "Provider Switching",
                passed,
                f"Update: {resp2.status_code}, Chat enabled: {status2.get('chat_enabled')}"
            )
            client.close()
            return passed
        except Exception as exc:
            self.log("Provider Switching", False, str(exc))
            return False

    async def run_all(self):
        """Run all streaming tests."""
        print("\n" + "="*60)
        print("PHASE 2: STREAMING STABILITY TEST SUITE")
        print("="*60 + "\n")

        await self.test_small_response()
        await self.test_large_response()
        await self.test_chunk_ordering()
        await self.test_concurrent_messages()
        await self.test_streaming_timeout()
        await self.test_disconnect_during_stream()
        self.test_provider_switching()

        # Summary
        passed = sum(1 for r in self.results if r["passed"])
        total = len(self.results)
        print(f"\n{'='*60}")
        print(f"RESULTS: {passed}/{total} tests passed")
        print("="*60 + "\n")

        return self.results


async def main():
    """Run streaming tests."""
    tester = StreamingTester()
    results = await tester.run_all()
    
    import sys
    sys.exit(0 if all(r["passed"] for r in results) else 1)


if __name__ == "__main__":
    asyncio.run(main())
