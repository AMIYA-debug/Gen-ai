from langchain_text_splitters import CharacterTextSplitter 
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("poem.pdf")

result2 = loader.load()

with open("content.txt","r") as file :
    result = file.read()

splitter = CharacterTextSplitter(
     chunk_size = 100,
     chunk_overlap = 0,
     separator=""
)
splitter2 = CharacterTextSplitter(
     chunk_size = 100,
     chunk_overlap = 0,
     separator=""
)

result3 = splitter2.split_documents(result2)

result1 = splitter.split_text(result)
print(result1)
print(len(result3))
print(type(result3))
print(result3[3].page_content)
print(result3[1].metadata)