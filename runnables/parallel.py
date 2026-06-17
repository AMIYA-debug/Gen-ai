from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import json
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnableSequence

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

prompt1 = PromptTemplate(
    template="make a tweet on the  {topic} keep it proffessional and include satire",
    input_variables=["topic"]
)
prompt2 = PromptTemplate(
    template="make a linedin post explaining the topic --> {topic}",
    input_variables=["topic"]
)
parser = StrOutputParser()

parallel_chain = RunnableParallel({
    "tweet": RunnableSequence(prompt1, model,parser),
    "linkedin": RunnableSequence(prompt2,model , parser)
})
result = parallel_chain.invoke({
    "topic": "AI"
})

with open("result2.json","w") as file:
    json.dump(result,file,indent=4)

prompt3 = PromptTemplate(
    template="Generate a brief of the {tweet} and {linkedin} post given by the user",
    input_variables=["tweet","linkedin"]
)
chain = RunnableSequence( prompt3, model , parser)
result2 = chain.invoke(result)

with open("result2.txt","a") as file:
    file.write(result2 + "\n")


parallel_chain.get_graph().print_ascii()
chain.get_graph().print_ascii()