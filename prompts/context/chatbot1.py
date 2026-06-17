from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os  

load_dotenv()


model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",   
)
chat_history = []
while True :
    user = input("You:")
    chat_history.append(user)
    if user== "exit":
        break
    result = model.invoke(chat_history)
    chat_history.append(result.content)
    print("AI:",result.content)


print(chat_history)
