from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import json
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnableSequence , RunnableBranch , RunnablePassthrough

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

prompt = PromptTemplate(
    template="write a report on {topic}",
    input_variables=["topic"]
)
parser= StrOutputParser()

prompt2= PromptTemplate(
    template="summarise the following text \n  {text}",
    input_variables=["text"]
)

report_gen_chain = RunnableSequence(prompt , model , parser)
branch_chain = RunnableBranch(
    (lambda x : len(x.split()) > 500 , RunnableSequence(prompt2 , model , parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(report_gen_chain , branch_chain)

result = final_chain.invoke({
    "topic": "Global bitcoin market right now"
})

with open("outputs/output5.tx","w") as file:
    file.write(result)


final_chain.get_graph().print_ascii()    
