from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("Chat with Gamma (type 'quit' to exit)\n")

while True:
    question = input("\nYou: ")
    if question.lower() in ["exit", "quit", "/bye"]:
        break

    messages.append({"role": "user", "content": question})

    stream = client.chat.completions.create(
        model="gemma4:e2b-it-q4_K_M",
        messages=messages,
        stream=True,
    )

    print("Gemma: ", end="", flush=True)
    full_reply = ""
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_reply += content
    print()

    messages.append({"role": "assistant", "content": full_reply})
