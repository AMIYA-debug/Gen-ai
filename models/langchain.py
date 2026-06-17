from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
import os 

llm = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

response = llm.invoke([
    SystemMessage(content="You are an AI/ML professor."),
    HumanMessage(content="What is overfitting?")
])

print(response.content)