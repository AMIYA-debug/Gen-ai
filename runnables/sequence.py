from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

prompt = PromptTemplate(
    template="make a joke on the {topic}",
    input_variables=["topic"]
)
prompt2 = PromptTemplate(
    template="explain the joke \n {text}",
    input_variables=["text"]
)
parser = StrOutputParser()

chain = RunnableSequence(prompt,model , parser,prompt2 , model , parser)

result = chain.invoke({
    "topic": "democrats"
})


with open("result.txt","a") as file:
    file.write(result + "\n")

chain.get_graph().print_ascii()