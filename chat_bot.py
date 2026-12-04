import ollama
message = [{"role": "system", "content": "You are a helpful assistant."}]

model = "gemma2:2b"
while True:
    user_input = input("You: ")
    if user_input == "bye":
        break

    user_role={"role": "user", "content": user_input}

    message.append(user_role)

    response=ollama.chat(model = model, messages = message)

    response=response.message.content

    print("Assistant: ", response)

    assistant_role={"role": "assistant", "content": response}
    message.append(assistant_role)