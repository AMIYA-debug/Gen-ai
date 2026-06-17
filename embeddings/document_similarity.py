from dotenv import load_dotenv
import os
from langchain_openai import  OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
load_dotenv()

embeddings_used = OpenAIEmbeddings(
    model= "text-embedding-3-small",
    api_key= os.getenv("MODEL_API_KEY"),
    base_url= "https://openrouter.ai/api/v1"
)

input = [
        "Virat Kohli is an Indian cricketer known for his aggressive batting style and leadership skills",
        "MS Dhoni is a former Indian cricketer and captain, renowned for his calm demeanor and finishing abilities",
        "Rohit Sharma is an Indian cricketer famous for his elegant batting and record-breaking double centuries",
        "Jasprit Bumrah is an Indian fast bowler known for his unique bowling action and ability to take wickets in crucial moments"
    ]
input_vector = embeddings_used.embed_documents(input)

query = "tell me about Virat Kohli"
query_vector = embeddings_used.embed_query(query)

max_similarity = -1
index = -1

for i,vecs in enumerate(input_vector):
    similarity = cosine_similarity([vecs], [query_vector])[0][0]
    if similarity > max_similarity:
        max_similarity = similarity
        index = i

        
print(f"Most similar document is {input[index]} with similarity {max_similarity}")     
    