from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://en.wikipedia.org/wiki/Lewis_Hamilton")

result = loader.load()

print(len(result))
print(result[0].page_content)