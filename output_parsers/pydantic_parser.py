from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel , EmailStr , Field
from langchain_core.output_parsers import PydanticOutputParser
import os

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
class Person(BaseModel):
    name : str = Field(description="name of a marvel character")
    age : int = Field(description="estimated age of that character",gt=18)
    city = str = Field(description="Which place the character lives in")

parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(
    template="Generate name , age and city of the fictional {series} character \n {format_instructions}",
    input_types=["series"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
)
chain = template | model | parser
 
result = chain.invoke({
    "series":"marvel"
})

with open("output3.txt","a") as file :
    file.write(result + "\n")