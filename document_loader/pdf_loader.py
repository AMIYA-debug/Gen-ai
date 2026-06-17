from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("poem.pdf")

result = loader.load()

print(type(result))
print(len(result))
print(result)
print(result[0].page_content)
print(result[1].page_content)
print(result[0].metadata)
print(result[1].metadata)

# for textual pdf use pypdf
# for tabular pyplumberloader
# scanned/image pdf amazontextextractorpdf
# need layout and image data pymupdf
# want structure extraction unstructuredpdfloader