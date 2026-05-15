import os


files = {

"core/sandbox/process_monitor.py": r'''
import psutil


class ProcessMonitor:

    def check_memory(
        self,
        limit_mb=500
    ):

        memory = psutil.virtual_memory()

        used = memory.used / (1024 * 1024)

        return used < limit_mb
''',

"core/sandbox/file_guard.py": r'''
class FileGuard:

    BLOCKED = [

        "C:/Windows",

        "/etc",

        "/bin"
    ]

    def is_safe(
        self,
        path
    ):

        for blocked in self.BLOCKED:

            if blocked in path:

                return False

        return True
''',

"core/sandbox/runtime_limits.py": r'''
class RuntimeLimits:

    TIMEOUT = 10

    MAX_RAM_MB = 500
''',

"core/sandbox/python_sandbox.py": r'''
import subprocess

from core.sandbox.runtime_limits import RuntimeLimits


class PythonSandbox:

    def run(
        self,
        file
    ):

        try:

            result = subprocess.run(

                ["python", file],

                capture_output=True,

                text=True,

                timeout=RuntimeLimits.TIMEOUT
            )

            return {

                "success": True,

                "stdout": result.stdout,

                "stderr": result.stderr
            }

        except subprocess.TimeoutExpired:

            return {

                "success": False,

                "error": "Execution Timeout"
            }

        except Exception as e:

            return {

                "success": False,

                "error": str(e)
            }
''',

"core/sandbox/sandbox_manager.py": r'''
from core.sandbox.python_sandbox import PythonSandbox

from core.sandbox.process_monitor import ProcessMonitor

from core.sandbox.file_guard import FileGuard


class SandboxManager:

    def __init__(self):

        self.python = PythonSandbox()

        self.monitor = ProcessMonitor()

        self.guard = FileGuard()

    def execute_python(
        self,
        file
    ):

        print("\\n🛡️ Sandbox Execution\\n")

        safe = self.guard.is_safe(
            file
        )

        if not safe:

            return {

                "success": False,

                "error": "Unsafe Path"
            }

        memory_ok = self.monitor.check_memory()

        if not memory_ok:

            return {

                "success": False,

                "error": "RAM Limit Exceeded"
            }

        result = self.python.run(
            file
        )

        return result
'''
}


for path, content in files.items():

    os.makedirs(

        os.path.dirname(path),

        exist_ok=True
    )

    with open(

        path,

        "w",

        encoding="utf-8"
    ) as f:

        f.write(content)

    print(f"✅ Built: {path}")


print("\\n🔥 Sandbox Runtime Ready")