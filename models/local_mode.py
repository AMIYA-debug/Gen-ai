from langchain_ollama import ChatOllama , OllamaEmbeddings

model = ChatOllama(
    model="gemma4:12b"
)
result = model.invoke("tell me about 7 wonders of world in 7 points")
print(result.content)