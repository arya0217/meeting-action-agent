from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3.2")
response = model.invoke("What are the action items")
print(response.content)