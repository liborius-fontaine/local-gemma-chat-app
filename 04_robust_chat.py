from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    timeout=300.0,  # Adapté à votre machine (5 minutes max par réponse)
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("Chat démarré (tapez 'exit' pour quitter).")

while True:
    question = input("\nYou: ")
    if question.lower() in ["exit", "quit", "/bye"]:
        break

    messages.append({"role": "user", "content": question})

    try:
        stream = client.chat.completions.create(
            model="gemma4:e2b-it-q4_K_M",  # Ou "my-gemma" pour votre tuteur Python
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

    except Exception as e:
        print(f"\n[Erreur] Impossible de joindre Gemma : {e}")
        print("Vérifiez qu'Ollama tourne bien en arrière-plan (sudo systemctl status ollama).")
        messages.pop()  # Retire la dernière question qui a échoué pour ne pas polluer l'historique
