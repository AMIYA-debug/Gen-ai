from langchain_ollama import ChatOllama

model = ChatOllama(
    model="qwen3.5:9b"
)
result = model.invoke("tell about the major tourist spot based on number of people visit in china in 5 points ")
print(result.content)