import requests


response = requests.get(
    "http://localhost:11434/api/tags"
)

data = response.json()

models = data.get("models", [])

print("\n🔥 النماذج الموجودة:\n")

for model in models:

    print(f"📦 {model['name']}")