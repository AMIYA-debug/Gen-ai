import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests
load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key= os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
@tool
def multiply(a:int , b:int) ->int:
    """given two number a nad b it returns the product"""
    return a*b

llm_with_tool=model.bind_tools([multiply])

query = HumanMessage("can you multiply 3 and 1000")
message = [query]
result = llm_with_tool.invoke(message)
message.append(result)


# print(result.tool_calls)
#[{'name': 'multiply', 'args': {'a': 3, 'b': 4}, 'id': 'chatcmpl-tool-a388ae3907328a4e', 'type': 'tool_call'}]

# result_mul = multiply.invoke(result.tool_calls[0]["args"])
# print(result_mul)
# 12

result_dict = multiply.invoke(result.tool_calls[0])
message.append(result_dict)
final_result = llm_with_tool.invoke(message)
print(final_result.content)





