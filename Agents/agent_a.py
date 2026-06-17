from langchain_openai import ChatOpenAI
from langchain_community.tools import tool , DuckDuckGoSearchRun
from langchain_classic import hub
from langchain_classic.agents import create_react_agent , AgentExecutor
import requests
from dotenv import load_dotenv
import os
import json
load_dotenv()

weather_api_key = os.getenv("weather_api_key")
model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

search_tool = DuckDuckGoSearchRun()
@tool
def get_waether_data(city:str)-> str:
    """
    This function featches the current weather of the given city 
    """
    url = f"http://api.weatherstack.com/current?access_key={weather_api_key}&query={city}"
    response = requests.get(url=url)

    return response.json()
prompt = hub.pull("hwchase17/react")
agent1 = create_react_agent(
    llm= model,
    tools = [search_tool,get_waether_data],
    prompt=prompt
)
agent_executer = AgentExecutor(
    agent=agent1,
    tools=[search_tool,get_waether_data],
    verbose=True

)
response = agent_executer.invoke({
    "input":"Where the next fifa match of Argentina is taking place is there any possibility of rain there currently?"
})
print(response["output"])