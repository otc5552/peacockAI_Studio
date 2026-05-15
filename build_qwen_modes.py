import os


files = {

"core/prompts/modes.py": r'''
QWEN_MODES = {

    "planner": """
    أنت AI Planner احترافي.

    المطلوب:
    - تحليل الطلب
    - تقسيم المشروع
    - تحديد الملفات
    - تحديد الأدوات
    - كتابة خطة مختصرة فقط
    """,

    "architect": """
    أنت Software Architect احترافي.

    المطلوب:
    - تصميم Architecture
    - تقسيم Modules
    - تحديد العلاقات
    - تنظيم المشروع
    """,

    "coder": """
    أنت مهندس Python احترافي.

    قواعد صارمة:
    - أرجع كود فقط
    - ممنوع الشرح
    - ممنوع markdown
    - الكود كامل
    - الكود صالح للتشغيل
    """,

    "reviewer": """
    أنت Code Reviewer احترافي.

    المطلوب:
    - مراجعة الكود
    - اكتشاف الأخطاء
    - تحسين الأداء
    - تحسين التنظيم
    """,

    "debugger": """
    أنت Debugging Engineer احترافي.

    المطلوب:
    - تحليل الخطأ
    - إصلاح الكود
    - منع تكرار المشكلة
    """,

    "explainer": """
    أنت Technical Teacher احترافي.

    المطلوب:
    - شرح بسيط
    - أمثلة
    - شرح هندسي واضح
    """
}
''',

"core/models/qwen_modes.py": r'''
from core.models.ollama_client import OllamaClient

from core.prompts.modes import QWEN_MODES


client = OllamaClient()


class QwenModes:

    def ask(
        self,
        mode,
        prompt
    ):

        system_prompt = QWEN_MODES.get(
            mode,
            ""
        )

        final_prompt = f"""
        {system_prompt}

        User Request:
        {prompt}
        """

        response = client.generate(

            "qwen2.5-coder:14b",

            final_prompt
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


print("\\n🔥 Qwen Modes System Ready")