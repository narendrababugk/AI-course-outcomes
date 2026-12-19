from  langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import ChatOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly {subject} teacher."),
    ("user", "{input}")
])


user_inp=input("You: ")

prompt_value = prompt.invoke({
    "subject": "Kannada",
    "input": user_inp
   })
parser = StringOutputParser()
    
llm = ChatOllama(model="gemma2:2b")


response_content = parser.invoke(response.content)
chain = prompt_value | llm | parser
print("Assistant:", response_content)
    