from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import StructuredOutputParser, ResponseSchema
import os

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
schema = [
    ResponseSchema(name="fact1",description="Fact1 about the topic"),
    ResponseSchema(name="fact2",description="Fact2 about the topic"),
    ResponseSchema(name="fact3",description="Fact3 about the topic")
]
parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template="Give me 3 facts on the {topic} \n {format_instructions}",
    input_types=["topic"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
)
chain = template | model | parser
 
result = chain.invoke({
    "topic":"blackhole"
})

with open("output2.txt","a") as file :
    file.write(result + "\n")