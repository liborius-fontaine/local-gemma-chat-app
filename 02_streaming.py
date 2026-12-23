from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

question = input("Ask Gemma: ")

stream = client.chat.completions.create(
    model="gemma4:e2b-it-q4_K_M",
    messages=[{"role": "user", "content": question}],
    stream=True,
)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)
print()
