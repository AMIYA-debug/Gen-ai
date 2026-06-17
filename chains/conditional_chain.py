from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os 
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel , Field 
from typing import Literal
from langchain_classic.schema.runnable import RunnableBranch , RunnableLambda
load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

parser2 = StrOutputParser()

class Feedback(BaseModel):
    sentiment : Literal["positive","negative"] = Field(description="Give the sentiment of the feedback")
parser= PydanticOutputParser(pydantic_object=Feedback)    

prompt1 = PromptTemplate(
    template="Classify the sentiment of the following feedbacks into positive or negative \n {feedback}  \n {format_instructions}",
    input_variables=["feedback"],
    partial_variables={"format_instructions":parser.get_format_instructions()}
)

classifier_chain = prompt1 | model | parser

prompt2 = PromptTemplate(
    template = "Write a short and empathetic response to this positive feedback in 2 lines \n {feedback}",
    input_variables=["feedback"]
)
prompt3 = PromptTemplate(
    template = "Write a short and empathetic response to this negative  feedback in 2 lines \n {feedback}",
    input_variables=["feedback"]
)

branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive" , prompt2 | model | parser2 ),
    (lambda x: x.sentiment == "negative", prompt3 | model | parser2),
    RunnableLambda(lambda x: "Couldnot load sentiment ")
)
chain = classifier_chain | branch_chain 

result = chain.invoke({
    "feedback":"This is a terrible product and i dont like it , very sad "
})

with open("conditional_output.txt","a") as file:
    file.write(result + "\n")


classifier_chain.get_graph().print_ascii()