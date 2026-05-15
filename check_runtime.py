#!/usr/bin/env python3
"""
Phase 1: Dependency and Runtime Verification
Checks all required components are installed and reachable.
"""

import sys
import subprocess
import json
import time
from pathlib import Path


class RuntimeChecker:
    def __init__(self):
        self.checks = []
        self.root = Path(__file__).parent

    def check(self, name: str, condition: bool, details: str = ""):
        """Record a check result."""
        status = "✓" if condition else "✗"
        print(f"{status} {name}: {details}" if details else f"{status} {name}")
        self.checks.append({"name": name, "passed": condition, "details": details})
        return condition

    def check_python_version(self):
        """Check Python version >= 3.8."""
        version = sys.version_info
        ok = version.major >= 3 and version.minor >= 8
        self.check(
            "Python Version",
            ok,
            f"{version.major}.{version.minor}.{version.micro}"
        )
        return ok

    def check_python_packages(self):
        """Check required Python packages."""
        packages = [
            "fastapi",
            "uvicorn",
            "pydantic",
            "httpx",
            "loguru",
            "python-dotenv",
        ]
        all_ok = True
        for pkg in packages:
            try:
                __import__(pkg.replace("-", "_"))
                self.check(f"Package: {pkg}", True)
            except ImportError:
                self.check(f"Package: {pkg}", False, "Not installed")
                all_ok = False
        return all_ok

    def check_project_structure(self):
        """Check project structure."""
        required = [
            "backend/app.py",
            "backend/studio_websocket.py",
            "backend/model_router.py",
            "frontend/src",
            "src-tauri",
        ]
        all_ok = True
        for path_str in required:
            path = self.root / path_str
            ok = path.exists()
            self.check(f"Path: {path_str}", ok)
            all_ok = all_ok and ok
        return all_ok

    def check_settings_file(self):
        """Check settings file location."""
        settings_dir = self.root / ".peacock_studio"
        ok = settings_dir.exists()
        self.check(
            "Settings Directory",
            ok,
            f"{settings_dir} {'found' if ok else 'not found (will be created)'}"
        )
        return True

    def check_env_file(self):
        """Check .env file."""
        env_file = self.root / ".env"
        if env_file.exists():
            self.check(".env File", True, "Found")
            return True
        else:
            self.check(".env File", False, "Not found (optional)")
            return True

    def check_ollama_reachable(self):
        """Check if Ollama is reachable."""
        try:
            import httpx
            client = httpx.Client(timeout=3.0)
            response = client.get("http://127.0.0.1:11434/api/tags")
            ok = response.status_code == 200
            self.check("Ollama Server", ok, "Reachable" if ok else f"Status {response.status_code}")
            return ok
        except Exception as exc:
            self.check("Ollama Server", False, str(exc))
            return False

    def check_backend_can_start(self):
        """Check if backend can be imported."""
        try:
            sys.path.insert(0, str(self.root))
            from backend.app import app
            self.check("Backend Import", True, "app.py imports successfully")
            return True
        except Exception as exc:
            self.check("Backend Import", False, str(exc))
            return False

    def check_frontend_structure(self):
        """Check frontend structure."""
        try:
            frontend_src = self.root / "frontend" / "src"
            required = [
                "App.jsx",
                "services/chatService.js",
                "services/apiClient.js",
                "hooks/useStudioWebSocket.js",
            ]
            all_ok = True
            for path_str in required:
                path = frontend_src / path_str
                ok = path.exists()
                self.check(f"Frontend: {path_str}", ok)
                all_ok = all_ok and ok
            return all_ok
        except Exception as exc:
            self.check("Frontend Structure", False, str(exc))
            return False

    def check_tauri_structure(self):
        """Check Tauri structure."""
        tauri_dir = self.root / "src-tauri"
        required = ["src/main.rs", "tauri.conf.json"]
        all_ok = True
        for path_str in required:
            path = tauri_dir / path_str
            ok = path.exists()
            self.check(f"Tauri: {path_str}", ok)
            all_ok = all_ok and ok
        return all_ok

    async def run_all(self):
        """Run all checks."""
        print("\n" + "="*60)
        print("PHASE 1: DEPENDENCY + RUNTIME VERIFICATION")
        print("="*60 + "\n")

        checks = [
            self.check_python_version,
            self.check_python_packages,
            self.check_project_structure,
            self.check_settings_file,
            self.check_env_file,
            self.check_ollama_reachable,
            self.check_backend_can_start,
            self.check_frontend_structure,
            self.check_tauri_structure,
        ]

        for check_func in checks:
            try:
                check_func()
            except Exception as exc:
                print(f"Error in {check_func.__name__}: {exc}")

        # Summary
        passed = sum(1 for c in self.checks if c["passed"])
        total = len(self.checks)
        print(f"\n{'='*60}")
        print(f"✓ PASSED: {passed}/{total} checks")
        print("="*60 + "\n")

        return self.checks


if __name__ == "__main__":
    import asyncio
    checker = RuntimeChecker()
    asyncio.run(checker.run_all())
