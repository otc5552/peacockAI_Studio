import os


files = {

    "core/intelligence/translator.py": '''
from core.models.qwen import ask_qwen


class Translator:

    def translate_for_coder(self, user_input):

        prompt = f"""
        أنت مترجم تقني احترافي.

        حول طلب المستخدم إلى وصف برمجي واضح
        لموديل برمجة AI.

        طلب المستخدم:
        {user_input}

        المطلوب:
        - وصف تقني واضح
        - بدون شرح طويل
        - ركز على التنفيذ
        """

        return ask_qwen(prompt)
''',

    "core/intelligence/attention.py": '''
class AttentionGateway:

    def analyze(self, text):

        text = text.lower()

        return {
            "needs_code": any(x in text for x in [
                "كود",
                "بايثون",
                "برنامج",
                "تطبيق"
            ]),

            "needs_ui": any(x in text for x in [
                "واجهة",
                "ui",
                "تصميم"
            ]),

            "needs_reasoning": any(x in text for x in [
                "فكر",
                "حلل",
                "اشرح"
            ])
        }
''',

    "core/intelligence/intent_engine.py": '''
class IntentEngine:

    def detect(self, user_input):

        text = user_input.lower()

        if "موقع" in text:
            return "website"

        if "لعبة" in text:
            return "game"

        if "تطبيق" in text:
            return "app"

        if "كود" in text or "بايثون" in text:
            return "coding"

        return "chat"
''',

    "core/intelligence/prompt_builder.py": '''
class PromptBuilder:

    def build_coding_prompt(
        self,
        translated_input,
        attention_data
    ):

        return f"""
        أنت وكيل برمجة احترافي.

        المطلوب:
        {translated_input}

        قواعد مهمة:
        - اكتب كود كامل
        - لا تشرح كثيرًا
        - ركز على التنفيذ

        بيانات الانتباه:
        {attention_data}
        """
'''
}


for path, content in files.items():

    os.makedirs(
        os.path.dirname(path),
        exist_ok=True
    )

    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())

    print(f"✅ تم إنشاء: {path}")


print("\n🔥 تم بناء طبقات الذكاء بنجاح")