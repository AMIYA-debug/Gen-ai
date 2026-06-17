from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.schema.runnable import RunnableParallel

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
prompt1 = PromptTemplate(
    template="Generate a short and simple notes on {topic}",
    input_variables=["topic"]
)
prompt2 = PromptTemplate(
    template="Generate a five short question quizes {report}",
    input_variables=["report"]
)
prompt3 = PromptTemplate(
    template="Merge the notes and quiz into a single document \n notes = {notes} , quiz = {quiz}",
    input_variables=["notes","quiz"]
)
parser = StrOutputParser()

parallel_chain = RunnableParallel({
    "notes" : prompt1 | model | parser ,
    "quiz" : prompt2 | model | parser 
})

merger_chain = prompt3 | model | parser

chain = parallel_chain | merger_chain


result = chain.invoke({
    "topic":"formula one",
    "report":"formula one"
})

with open("chain_output.txt","a") as file:
    file.write(result + "\n")
    
chain.get_graph().print_ascii()