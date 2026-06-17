from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
prompt1 = PromptTemplate(
    template="Generate a detailed report on the {topic}",
    input_variables=["topic"]
)
prompt2 = PromptTemplate(
    template="Generate five key points from the {report}",
    input_variables=["report"]
)
parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

# result = chain.invoke({
#     "topic":"formula one"
# })

# print(result)
chain.get_graph().print_ascii()