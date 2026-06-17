from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size= 100,
    chunk_overlap = 0
)

with open("content.txt","r") as file:
    result = file.read()

chunks = splitter.split_text(result)
print(len(chunks))
print(chunks)
