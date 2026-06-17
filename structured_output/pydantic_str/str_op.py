from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Optional , Literal
import os 
from pydantic import BaseModel, EmailStr , Field

load_dotenv()

model = ChatOpenAI(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
class review(BaseModel):
    theme : list[str] = Field(description="The key theme of review in maximum 5 points ")
    summary : str = Field(description="Two line summary of the review")
    sentiment : Literal["positive","negative","neutral"] = Field(description="Find out the sentiment of the the review") 
    pros : Optional[list[str]] = Field(default=None,description="Mention all the pros mentioned ii review in one line")
    cons : Optional[list[str]] = Field(default=None,description="Mention all the cons mentioned ii review in one line")
    name : Optional[str] = Field (default=None,description="Find the name who made the review")
    email : Optional[EmailStr] = Field(default=None,description="Find out the emaila ddress given in the review")

structured_model = model.with_structured_output(review)

result = structured_model.invoke("Very terrible bad battery and i received damaged product the camera is decent but the software is very bad , doesnt com with latest android By - Amiya , email - amiya@gmail.com ")
print(result.theme)
print(result.summary)
print(result.sentiment)
print(result.pros)
print(result.cons)
print(result.name)
print(result.email)