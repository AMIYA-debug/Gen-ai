from dotenv import load_dotenv
import os 
from langchain_openai import ChatOpenAI
# from langchain_experimental.text_splitter import SemanticChunker

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
text = ""
# text_splitter = SemanticChunker(
#     model , breakpoint_threshhold_type="standard_deviation",
#     breakpoint_threshold_amount = 1
# )
# docs = text_splitter.create_document([text])
# print(len(docs))
# print(docs)

