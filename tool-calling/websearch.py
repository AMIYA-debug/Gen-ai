import os
import json
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

load_dotenv()

api=os.getenv("currency_api_key")
model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

@tool
def convert_factor(base_currency: str, target_currency: str) -> dict:
    """This function fetches the currency conversion factor between base currency and target currency"""
    
    url = f"https://v6.exchangerate-api.com/v6/{api}/pair/{base_currency}/{target_currency}"
    
    response = requests.get(url)

    return response.json()

model_tool = model.bind_tools([convert_factor])

query = HumanMessage(
    "What is the current conversion rate from USD to INR and convert 1000 dollars to INR"
)

messages = [query]

ai_ans = model_tool.invoke(messages)

messages.append(ai_ans)

for tool_call in ai_ans.tool_calls:

    if tool_call["name"] == "convert_factor":

        tool_result = convert_factor.invoke(tool_call["args"])

        messages.append(
            ToolMessage(
                content=json.dumps(tool_result),
                tool_call_id=tool_call["id"]
            )
        )

final_ans = model_tool.invoke(messages)

print(final_ans.content)