from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import json
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnablePassthrough , RunnableParallel , RunnableLambda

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

joke = RunnableSequence(prompt , model , parser)

parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation":RunnableSequence(prompt2, model , parser),
    "word_count": RunnableLambda(lambda x : len(x.split()))
})

chain = RunnableSequence(joke , parallel_chain)

result = chain.invoke({
    "topic": "formula one"
})


with open("result4.json","w") as file:
    json.dump(result,file,indent=4)

chain.get_graph().print_ascii()