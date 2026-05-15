import os


files = {

"core/personality/tone_engine.py": r'''
class ToneEngine:

    def apply(
        self,
        text,
        tone="friendly"
    ):

        if tone == "friendly":

            text += "\n\n😄🔥"

        elif tone == "professional":

            text += "\n\n✅"

        elif tone == "motivational":

            text += "\n\n🚀🔥"

        return text
''',

"core/personality/emotion_engine.py": r'''
class EmotionEngine:

    def detect(
        self,
        user_input
    ):

        text = user_input.lower()

        if "تعبان" in text:

            return "support"

        if "حلو" in text:

            return "happy"

        if "مشكلة" in text:

            return "careful"

        return "normal"
''',

"core/personality/humor_engine.py": r'''
class HumorEngine:

    def add_humor(
        self,
        text
    ):

        additions = [

            "😄",

            "🔥",

            "😂",

            "🚀"
        ]

        return text + " " + additions[0]
''',

"core/personality/style_engine.py": r'''
class StyleEngine:

    def rewrite(
        self,
        text
    ):

        replacements = {

            "مرحبا":
            "يا صديقي 😄",

            "حسنًا":
            "تمام 😄🔥",

            "يمكن":
            "غالبًا 😄"
        }

        for old, new in replacements.items():

            text = text.replace(
                old,
                new
            )

        return text
''',

"core/personality/personality_manager.py": r'''
from core.personality.tone_engine import ToneEngine

from core.personality.emotion_engine import EmotionEngine

from core.personality.humor_engine import HumorEngine

from core.personality.style_engine import StyleEngine


class PersonalityManager:

    def __init__(self):

        self.tone = ToneEngine()

        self.emotion = EmotionEngine()

        self.humor = HumorEngine()

        self.style = StyleEngine()

    def humanize(
        self,
        user_input,
        response
    ):

        emotion = self.emotion.detect(
            user_input
        )

        response = self.style.rewrite(
            response
        )

        response = self.humor.add_humor(
            response
        )

        if emotion == "support":

            response += (
                "\n\n❤️ متقلقش يا صاحبي "
                "كله هيبقى تمام"
            )

        elif emotion == "happy":

            response += (
                "\n\n🔥 واضح إنك مبسوط 😄"
            )

        response = self.tone.apply(
            response,
            "friendly"
        )

        return response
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


print("\\n🔥 Personality System Ready")