from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings , ChatOpenAI
from langchain_core.documents import Document
from dotenv import load_dotenv
from langchain_classic.retrievers import MultiQueryRetriever , ContextualCompressionRetriever 
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
import os

load_dotenv()
llm = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
model = OpenAIEmbeddings(
    model= "text-embedding-3-small",
    api_key= os.getenv("MODEL_API_KEY"),
    base_url= "https://openrouter.ai/api/v1" 
)

documents = [
    Document(
        page_content="""
Question: Why is climate change happening?

Answer:
Climate change is happening because humans burn fossil fuels such as coal, oil, and natural gas. This releases greenhouse gases into the atmosphere.
""",
        metadata={"topic": "Cause of Climate Change"}
    ),

    Document(
        page_content="""
Question: What are greenhouse gases?

Answer:
Greenhouse gases are gases that trap heat in Earth's atmosphere. Examples include carbon dioxide, methane, and nitrous oxide.
""",
        metadata={"topic": "Greenhouse Gases"}
    ),

    Document(
        page_content="""
Question: What causes global warming?

Answer:
Global warming is caused by increasing greenhouse gas concentrations that trap more heat and raise Earth's average temperature.
""",
        metadata={"topic": "Global Warming"}
    )
]

vector_store = Chroma(
    embedding_function=model,
    persist_directory="chroma_db",
    collection_name="climate4"
)
vector_store.add_documents(documents)

cr = ContextualCompressionRetriever(
    base_retriever=vector_store.as_retriever(search_kwargs={"k": 2}),
    base_compressor=LLMChainExtractor.from_llm(llm)
)
query = "why climate change is happening "
results= cr.invoke(query)

for i,doc in enumerate(results):
    print(f"{i}: Results are==========")
    print(doc.page_content)
