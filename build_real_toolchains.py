import os


files = {

"core/web/react_builder.py": r'''
import os


class ReactBuilder:

    def create_project(
        self,
        name="react_app"
    ):

        os.system(

            f"npm create vite@latest {name} -- --template react"

        )

        return {
            "success": True,
            "project": name
        }
''',

"core/web/npm_runtime.py": r'''
import subprocess


class NPMRuntime:

    def install(
        self,
        path
    ):

        result = subprocess.run(

            "npm install",

            cwd=path,

            shell=True,

            capture_output=True,

            text=True
        )

        return {

            "success":
            result.returncode == 0,

            "stdout":
            result.stdout,

            "stderr":
            result.stderr
        }

    def run_dev(
        self,
        path
    ):

        subprocess.Popen(

            "npm run dev",

            cwd=path,

            shell=True
        )

        return {
            "success": True
        }
''',

"core/android/gradle_builder.py": r'''
import subprocess


class GradleBuilder:

    def build(
        self,
        project_path
    ):

        result = subprocess.run(

            "gradlew assembleDebug",

            cwd=project_path,

            shell=True,

            capture_output=True,

            text=True
        )

        return {

            "success":
            result.returncode == 0,

            "stdout":
            result.stdout,

            "stderr":
            result.stderr
        }
''',

"core/android/apk_exporter.py": r'''
import os


class APKExporter:

    def find_apk(
        self,
        project_path
    ):

        for root, dirs, files in os.walk(project_path):

            for file in files:

                if file.endswith(".apk"):

                    return os.path.join(
                        root,
                        file
                    )

        return None
''',

"core/runtime/live_preview.py": r'''
import webbrowser


class LivePreview:

    def open(
        self,
        url="http://localhost:5173"
    ):

        webbrowser.open(url)

        return {
            "success": True
        }
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:

        f.write(content)

    print(f"✅ Built: {path}")


print("\\n🔥 Real Toolchains Ready")