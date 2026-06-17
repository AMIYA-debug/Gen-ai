from langchain_ollama import ChatOllama

model = ChatOllama(
    model="codegemma:latest"
)
result = model.invoke("hello")
print(result.content)