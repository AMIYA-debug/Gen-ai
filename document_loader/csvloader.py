from langchain_community.document_loaders import CSVLoader

loader = CSVLoader("test.csv")
result = loader.load()

print(len(result))
print(result)
print(result[1].page_content)
print(result[1].metadata)