import os


content = r'''
from core.models.ollama_client import OllamaClient


client = OllamaClient()


def ask_deepseek(prompt):

    strict_prompt = f"""
    أنت مولد أكواد احترافي.

    ممنوع:
    - الشرح
    - الكلام العادي
    - markdown
    - ```python
    - أي نص غير الكود

    المطلوب:
    أرجع كود Python فقط صالح للتشغيل.

    الطلب:
    {prompt}
    """

    response = client.generate(
        "deepseek-coder:latest",
        strict_prompt
    )

    # إزالة markdown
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


with open(
    "core/models/deepseek.py",
    "w",
    encoding="utf-8"
) as f:

    f.write(content)


print("✅ DeepSeek Fixed")