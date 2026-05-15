import os


files = {

"core/models/qwen.py": r'''
from core.models.ollama_client import OllamaClient


client = OllamaClient()


def ask_qwen(prompt):

    strict_prompt = f"""
    أنت مهندس برمجيات احترافي.

    قواعد صارمة:

    - أرجع كود فقط
    - ممنوع الشرح
    - ممنوع markdown
    - ممنوع الكلام العادي
    - الكود يجب أن يكون كامل
    - الكود يجب أن يكون صالح للتشغيل
    - لا تكتب أي نص خارج الكود

    الطلب:
    {prompt}
    """

    response = client.generate(
        "qwen2.5-coder:14b",
        strict_prompt
    )

    response = response.replace(
        "```python",
        ""
    )

    response = response.replace(
        "```",
        ""
    )

    return response.strip()
''',

"core/models/deepseek.py": r'''
from core.models.qwen import ask_qwen


def ask_deepseek(prompt):

    # تحويل كامل إلى Qwen

    return ask_qwen(prompt)
''',

"core/cognition/executor.py": r'''
from core.models.qwen import ask_qwen


class CognitiveExecutor:

    def execute(self, prompt):

        return ask_qwen(prompt)
''',

"core/cognition/router.py": r'''
class CognitiveRouter:

    def select_model(
        self,
        intent,
        attention
    ):

        return {
            "main_brain": "qwen2.5-coder:14b",
            "reasoning": "qwen2.5-coder:14b",
            "coding": "qwen2.5-coder:14b",
            "reflection": "qwen2.5-coder:14b"
        }
'''
}


for path, content in files.items():

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(content)

    print(f"✅ Updated: {path}")


print("\\n🔥 Fully Migrated To Qwen")
