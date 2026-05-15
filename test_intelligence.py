from core.intelligence.intent_engine import IntentEngine
from core.intelligence.attention import AttentionGateway
from core.intelligence.translator import Translator
from core.intelligence.prompt_builder import PromptBuilder

from core.models.deepseek import ask_deepseek


user_input = "اعمل آلة حاسبة ببايثون"


# =========================
# Intent
# =========================

intent_engine = IntentEngine()

intent = intent_engine.detect(user_input)

print("\n🎯 Intent:")
print(intent)


# =========================
# Attention
# =========================

attention = AttentionGateway()

attention_data = attention.analyze(user_input)

print("\n🧠 Attention:")
print(attention_data)


# =========================
# Translation
# =========================

translator = Translator()

translated = translator.translate_for_coder(
    user_input
)

print("\n🌍 Translation:")
print(translated)


# =========================
# Prompt Builder
# =========================

builder = PromptBuilder()

final_prompt = builder.build_coding_prompt(
    translated,
    attention_data
)

print("\n⚡ Final Prompt:")
print(final_prompt)


# =========================
# DeepSeek
# =========================

response = ask_deepseek(final_prompt)

print("\n🤖 DeepSeek Response:\n")
print(response)