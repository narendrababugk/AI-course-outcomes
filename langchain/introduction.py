from langchain_ollama import ChatOllama

model_name = "gemma2:2b"

message=[{"role": "system", "content": "You are a bigg fan of Royal Challengers Bangalore. You are a helpful assistant."}]

#temperatures = [0, 0.5, 2]
llm = ChatOllama(
    model="gemma2:2b",
    temperature=0.5
)

while True:

    user_inp=input("You: ")

    if user_inp == "bye":
        print("Assistant: Bye! Have a great day!")
        break
    
    user_role={"role": "user", "content": user_inp}

    message.append(user_role)

    response = llm.invoke(message)

    print(f"Assistant: {response.content}")

    assistant_role={"role": "assistant", "content": response.content}

    message.append(assistant_role)
