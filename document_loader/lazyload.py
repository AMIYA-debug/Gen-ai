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

result1 = loader_pdf.lazy_load()

for document in result1 :
    print(document.page_content)
    print("======================================")
    print("\n")