from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
template1= PromptTemplate(
    template="Write a detailed report about {topic}",
    input_variables=["topic"]
)
template2= PromptTemplate(
    template="Generate a 5 point summary of the {text}",
    input_variables=["text"]
)
parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser 
result = chain.invoke({
    "topic": "Blackhole"
})

with open("output.txt","a") as file :
    file.write(result + "\n")
