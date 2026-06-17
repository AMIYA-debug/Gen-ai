from dotenv import load_dotenv
import os 
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate , MessagesPlaceholder
from langchain_core.messages import HumanMessage , AIMessage

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",   
)

chat_template = ChatPromptTemplate([
    (
        "system",
        "You are a strict {domain} expert who answers in 2 lines in a sharp and point-to-point tone."
    ),
    MessagesPlaceholder(variable_name="history")
])

chain = chat_template | model
history = []
domain = input("Enter domain:")

while True :
    user = input("You: ")
    if user.lower() == "exit":
        break
    history.append(HumanMessage(content=user))
    result = chain.invoke({
        "domain": domain ,
        "history":history
    })
    print("AI: ",result.content)
    history.append(AIMessage(content=result.content))



print(history)    

