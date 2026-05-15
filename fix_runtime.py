import os


files = {

"core/models/ollama_client.py": '''
import requests


class OllamaClient:

    def __init__(self):

        self.base_url = "http://localhost:11434/api/chat"

    def generate(
        self,
        model,
        prompt,
        timeout=120
    ):

        print(f"\\n🚀 جاري إرسال الطلب إلى: {model}")

        try:

            response = requests.post(

                self.base_url,

                json={

                    "model": model,

                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],

                    "stream": False
                },

                timeout=timeout
            )

            print(f"✅ Status Code: {response.status_code}")

            data = response.json()

            print("✅ تم استلام الرد")

            return data["message"]["content"]

        except requests.exceptions.Timeout:

            return "⏱️ انتهى وقت الانتظار"

        except requests.exceptions.ConnectionError:

            return "❌ فشل الاتصال بـ Ollama"

        except Exception as e:

            return f"❌ Error: {str(e)}"
''',

"core/models/qwen.py": '''
from core.models.ollama_client import OllamaClient


client = OllamaClient()


def ask_qwen(prompt):

    print("\\n🧠 تشغيل موديل الترجمة...")

    return client.generate(
        "mistral:7b",
        prompt
    )
''',

"core/models/deepseek.py": '''
from core.models.ollama_client import OllamaClient


client = OllamaClient()


def ask_deepseek(prompt):

    print("\\n🤖 تشغيل موديل البرمجة...")

    return client.generate(
        "deepseek-coder:latest",
        prompt
    )
'''
}


for path, content in files.items():

    with open(path, "w", encoding="utf-8") as f:

        f.write(content.strip())

    print(f"✅ Updated: {path}")


print("\\n🔥 Runtime Fixed Successfully")
