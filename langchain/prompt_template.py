from  langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly {subject} teacher."),
    ("user", "{input}")
])
model = "gemma2:2b"
while True:

    user_inp=input("You: ")

    if user_inp == "bye":
        print("Assistant: Bye! Have a great day!")
        break

    prompt_value = prompt.invoke({
    "subject": "Kannada",
    "input": user_inp
   })

    llm = ChatOllama(model=model)
    response = llm.invoke(prompt_value)
    print("Assistant:", response.content)