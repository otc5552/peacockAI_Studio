import os


files = {

"core/security/permissions.py": '''
class PermissionManager:

    def __init__(self):

        self.allowed_folders = [
            "generated",
            "workspace",
            "exports"
        ]

    def is_allowed(
        self,
        path
    ):

        return any(
            path.startswith(folder)
            for folder in self.allowed_folders
        )
''',

"core/cognition/workspace_manager.py": '''
import os


class WorkspaceManager:

    def setup(self):

        folders = [
            "generated",
            "workspace",
            "exports",
            "logs"
        ]

        for folder in folders:

            os.makedirs(
                folder,
                exist_ok=True
            )

        return folders
''',

"core/cognition/builder.py": '''
import subprocess


class ProjectBuilder:

    def build_python(
        self,
        path
    ):

        try:

            result = subprocess.run(

                [
                    "pyinstaller",
                    "--onefile",
                    path
                ],

                capture_output=True,
                text=True
            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr
            }

        except Exception as e:

            return {
                "success": False,
                "stderr": str(e)
            }
''',

"core/cognition/tester.py": '''
class AutoTester:

    def analyze_output(
        self,
        result
    ):

        if result.get("success"):

            return {
                "status": "passed"
            }

        return {
            "status": "failed",
            "error": result.get("stderr")
        }
''',

"core/cognition/exporter.py": '''
import shutil
import os


class Exporter:

    def export_project(
        self,
        source,
        name
    ):

        os.makedirs(
            "exports",
            exist_ok=True
        )

        destination = f"exports/{name}"

        shutil.copy(
            source,
            destination
        )

        return destination
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:

        f.write(content.strip())

    print(f"✅ Built: {path}")


print("\\n🔥 Super Agent System Ready")