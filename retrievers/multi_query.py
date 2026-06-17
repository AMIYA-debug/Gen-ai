from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings , ChatOpenAI
from langchain_core.documents import Document
from dotenv import load_dotenv
from langchain_classic.retrievers import MultiQueryRetriever
import os

load_dotenv()
llm = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
model = OpenAIEmbeddings(
    model= "text-embedding-3-small",
    api_key= os.getenv("MODEL_API_KEY"),
    base_url= "https://openrouter.ai/api/v1" 
)

doc1 = Document(
    page_content="Climate change refers to long-term shifts in temperature and weather patterns, primarily caused by human activities such as burning fossil fuels.",
    metadata={"topic": "Climate Change Basics"}
)

doc2 = Document(
    page_content="Greenhouse gases such as carbon dioxide, methane, and nitrous oxide trap heat in the Earth's atmosphere and contribute to global warming.",
    metadata={"topic": "Greenhouse Gases"}
)

doc3 = Document(
    page_content="Global warming is the long-term increase in Earth's average surface temperature due to increased concentrations of greenhouse gases.",
    metadata={"topic": "Global Warming"}
)

doc4 = Document(
    page_content="Rising sea levels are one of the major consequences of climate change, caused by melting glaciers and thermal expansion of seawater.",
    metadata={"topic": "Sea Level Rise"}
)

doc5 = Document(
    page_content="Extreme weather events such as hurricanes, floods, droughts, and heatwaves are becoming more frequent and intense due to climate change.",
    metadata={"topic": "Extreme Weather"}
)

doc6 = Document(
    page_content="Deforestation accelerates climate change by reducing the number of trees that absorb carbon dioxide from the atmosphere.",
    metadata={"topic": "Deforestation"}
)

doc7 = Document(
    page_content="Renewable energy sources such as solar, wind, and hydropower help reduce greenhouse gas emissions and combat climate change.",
    metadata={"topic": "Renewable Energy"}
)

doc8 = Document(
    page_content="The Paris Agreement is an international treaty aimed at limiting global warming and strengthening global responses to climate change.",
    metadata={"topic": "Paris Agreement"}
)

doc9 = Document(
    page_content="Climate change threatens biodiversity by altering habitats, disrupting ecosystems, and increasing the risk of species extinction.",
    metadata={"topic": "Biodiversity"}
)

doc10 = Document(
    page_content="Individuals can help mitigate climate change by conserving energy, reducing waste, using public transport, and supporting sustainable practices.",
    metadata={"topic": "Climate Action"}
)

documents = [
    doc1, doc2, doc3, doc4, doc5,
    doc6, doc7, doc8, doc9, doc10
]

vector_store = Chroma(
    embedding_function=model,
    persist_directory="chroma_db",
    collection_name="climate"
)
vector_store.add_documents(documents)

mqr = MultiQueryRetriever.from_llm(
    llm=llm,
    retriever=vector_store.as_retriever(search_kwargs={"k": 2})
)
query = "why climate change is happening "
results= mqr.invoke(query)

for i,doc in enumerate(results):
    print(f"{i}: Results are==========")
    print(doc.page_content)