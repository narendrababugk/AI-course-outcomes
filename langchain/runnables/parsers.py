from  langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import ChatOutputParser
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
    parser = StringOutputParser()
    
    llm = ChatOllama(model=model)
    response = llm.invoke(prompt_value)
    response_content = parser.invoke(response.content)
    print("Assistant:", response_content)
    