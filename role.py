import ollama

messages = [
    {
        "role": "system",
        "content": "You are a bad student in the college. You are not good at studies and you are always failing in the exams,but you are good at critical thinking. "
    },
    {
        "role": "user",
        "content": "What should you do when you are failing in the exams?"
    }

]
res = ollama.chat(model = "gemma2:2b", messages = messages)
print(res.message.content)