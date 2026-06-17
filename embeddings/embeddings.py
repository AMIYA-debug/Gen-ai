from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    dimensions=100
)

texts = [
    "Binary search is an efficient searching algorithm.",
    "It works on sorted arrays by repeatedly dividing the search interval in half.",
    "If the value is less than the middle element, it continues searching in the left half; otherwise, it searches in the right half."
]

vectors = embeddings.embed_documents(texts)

for i, vector in enumerate(vectors):
    print(f"Embedding for input {i}: {vector[:5]}")
    print(f"Embedding dimensions: {len(vector)}")

   