import os


files = {

"core/validators/code_validator.py": r'''
import ast


class CodeValidator:

    def validate_python(
        self,
        code
    ):

        try:

            ast.parse(code)

            return {
                "valid": True,
                "error": None
            }

        except Exception as e:

            return {
                "valid": False,
                "error": str(e)
            }
''',

"core/tools/dependency_installer.py": r'''
import subprocess
import re


class DependencyInstaller:

    def install_missing(
        self,
        error
    ):

        match = re.search(

            r"No module named '(.+?)'",

            error
        )

        if not match:

            return None

        module = match.group(1)

        print(f"\\n📦 Installing: {module}")

        result = subprocess.run(

            ["pip", "install", module],

            capture_output=True,
            text=True
        )

        return {
            "module": module,
            "success": result.returncode == 0,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
''',

"core/tools/tool_router.py": r'''
class ToolRouter:

    def detect_environment(
        self,
        user_input
    ):

        text = user_input.lower()

        if any(x in text for x in [
            "android",
            "apk",
            "اندرويد"
        ]):

            return "android"

        if any(x in text for x in [
            "website",
            "html",
            "react",
            "موقع"
        ]):

            return "web"

        return "desktop"
''',

"core/prompts/coding_prompt.py": r'''
STRICT_CODING_PROMPT = """
أنت محرك توليد أكواد احترافي.

قواعد صارمة:

- ممنوع الكلام العادي
- ممنوع الشرح
- ممنوع markdown
- ممنوع التعليقات الطويلة
- أرجع كود فقط
- الكود يجب أن يكون كامل
- الكود يجب أن يكون قابل للتشغيل
- لا تقل آسف
- لا تشرح
- لا تتحدث كبشري

أرجع كود Python فقط.
"""
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:

        f.write(content)

    print(f"✅ Created: {path}")


print("\\n🔥 Brain Upgrade Complete")