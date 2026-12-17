import ollama

MODEL = "llama3.2"

messages = [
    {"role": "system", "content": "You are a friendly assistant. Keep answers short."}
]

print("Chatbot ready. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ("quit", "exit"):
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(model=MODEL, messages=messages)
    reply = response["message"]["content"]

    messages.append({"role": "assistant", "content": reply})
    print(f"Bot: {reply}\n")
