
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Obligatoire pour la bibliothèque, mais ignoré par Ollama
)

question = input("Ask Gemma: ")

response = client.chat.completions.create(
    model="gemma4:e2b-it-q4_K_M",
    messages=[{"role": "user", "content": question}],
)

print(response.choices[0].message.content)
