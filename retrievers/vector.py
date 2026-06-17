from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
import os

load_dotenv()

model = OpenAIEmbeddings(
    model= "text-embedding-3-small",
    api_key= os.getenv("MODEL_API_KEY"),
    base_url= "https://openrouter.ai/api/v1" 
)

doc1 = Document(
    page_content="Lewis Hamilton is a seven-time Formula 1 World Champion known for his consistency, racecraft, and record-breaking success.",
    metadata={"driver": "Lewis Hamilton"}
)

doc2 = Document(
    page_content="Max Verstappen is a Dutch Formula 1 driver known for his aggressive driving style and multiple world championships.",
    metadata={"driver": "Max Verstappen"}
)

doc3 = Document(
    page_content="Charles Leclerc is a Monegasque Formula 1 driver recognized for his exceptional qualifying pace and speed.",
    metadata={"driver": "Charles Leclerc"}
)

doc4 = Document(
    page_content="Lando Norris is a British Formula 1 driver racing for McLaren and is considered one of the brightest young talents in the sport.",
    metadata={"driver": "Lando Norris"}
)

doc5 = Document(
    page_content="Oscar Piastri is an Australian Formula 1 driver who won Formula Renault, Formula 3, and Formula 2 before reaching F1.",
    metadata={"driver": "Oscar Piastri"}
)

doc6 = Document(
    page_content="George Russell is a British Formula 1 driver known for his strong qualifying performances and analytical approach.",
    metadata={"driver": "George Russell"}
)

doc7 = Document(
    page_content="Fernando Alonso is a two-time Formula 1 World Champion from Spain and one of the most experienced drivers in the sport.",
    metadata={"driver": "Fernando Alonso"}
)

doc8 = Document(
    page_content="Carlos Sainz is a Spanish Formula 1 driver respected for his consistency, adaptability, and technical feedback.",
    metadata={"driver": "Carlos Sainz"}
)

doc9 = Document(
    page_content="Kimi Antonelli is an Italian Formula 1 driver regarded as one of the most promising young talents in motorsport.",
    metadata={"driver": "Kimi Antonelli"}
)

doc10 = Document(
    page_content="Yuki Tsunoda is a Japanese Formula 1 driver known for his speed, determination, and aggressive racing style.",
    metadata={"driver": "Yuki Tsunoda"}
)

documents = [
    doc1, doc2, doc3, doc4, doc5,
    doc6, doc7, doc8, doc9, doc10
]

vector_store = Chroma(
    embedding_function=model,
    persist_directory="chroma_db",
    collection_name="f1_drivers"
)
vector_store.add_documents(documents)

retriever= vector_store.as_retriever(kwargs=2)
query = "for what lewis hamilton is famous for"
results= retriever.invoke(query)

for i,doc in enumerate(results):
    print(f"{i}: Results are==========")
    print(doc.page_content)