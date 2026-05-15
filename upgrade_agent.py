import os


files = {

"core/cognition/self_corrector.py": '''
from core.models.deepseek import ask_deepseek


class SelfCorrector:

    def fix_code(
        self,
        code,
        error
    ):

        prompt = f"""
        أصلح الكود التالي.

        الخطأ:
        {error}

        الكود:
        {code}

        المطلوب:
        - إصلاح كامل
        - إعادة الكود كامل
        """

        return ask_deepseek(prompt)
''',

"core/cognition/file_manager.py": '''
import os


class FileManager:

    def save_code(
        self,
        filename,
        code
    ):

        os.makedirs(
            "generated",
            exist_ok=True
        )

        path = f"generated/{filename}"

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(code)

        return path
''',

"core/cognition/runner.py": '''
import subprocess


class CodeRunner:

    def run_python(
        self,
        path
    ):

        try:

            result = subprocess.run(

                ["python", path],

                capture_output=True,
                text=True,
                timeout=30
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

"core/cognition/auto_agent.py": '''
from core.cognition.system import PeacockCognition

from core.cognition.file_manager import FileManager
from core.cognition.runner import CodeRunner
from core.cognition.self_corrector import SelfCorrector


class AutoAgent:

    def __init__(self):

        self.brain = PeacockCognition()

        self.files = FileManager()

        self.runner = CodeRunner()

        self.corrector = SelfCorrector()

    def run(
        self,
        user_input
    ):

        response = self.brain.executor.execute(
            user_input
        )

        print("\\n🧠 Generated Code:\\n")
        print(response)

        # =====================
        # Save
        # =====================

        path = self.files.save_code(
            "generated_app.py",
            response
        )

        print(f"\\n💾 Saved: {path}")

        # =====================
        # Run
        # =====================

        result = self.runner.run_python(path)

        print("\\n🚀 Execution Result:")
        print(result)

        # =====================
        # Self Correction
        # =====================

        if not result["success"]:

            print("\\n🛠️ محاولة إصلاح الخطأ...")

            fixed_code = self.corrector.fix_code(
                response,
                result["stderr"]
            )

            fixed_path = self.files.save_code(
                "generated_app_fixed.py",
                fixed_code
            )

            print(f"\\n✅ Fixed File: {fixed_path}")
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:

        f.write(content.strip())

    print(f"✅ Created: {path}")


print("\\n🔥 Agent Upgrade Complete")