from langchain_community.document_loaders import TextLoader

loader = TextLoader("poem.txt", encoding='utf-8')

docs = loader.load()
print(type(docs))
print(docs)
print(docs[0])
print(docs[0].page_content)
print(docs[0].metadata)