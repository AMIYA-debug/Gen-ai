from langchain_community.document_loaders import DirectoryLoader , TextLoader , PyPDFLoader

loader_pdf = DirectoryLoader(
    "file_dir",
    glob= "**/*.pdf",
    loader_cls=PyPDFLoader,
    recursive=True
)
loader_txt = DirectoryLoader(
     "file_dir",
     glob="**/*.txt",
     loader_cls=TextLoader,
     recursive=True
)

result1 = loader_pdf.load()
result2 = loader_txt.load()

print(result1[0].page_content)
print(result2[0].page_content)