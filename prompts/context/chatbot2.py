from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage , AIMessage , HumanMessage
import os  

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",   
)
message = [
    SystemMessage(content="You are a skilled doctor giving pin point harsh 2 line answers"),
]
while True :
    user = input("You:")
    message.append(HumanMessage(content=user))
    if user== "exit":
        break
    result = model.invoke(message)
    message.append(AIMessage(content=result.content))
    print("AI:",result.content)


print(message)