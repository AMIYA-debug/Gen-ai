from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict , Annotated , Optional
import os 

load_dotenv()

model = ChatOpenAI(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
class review(TypedDict):
    theme : Annotated[list[str],"Discuss all the key points "]
    summary : Annotated[str,"A brief summary of the review in 2 lines"]
    sentiment : Annotated[str ,"Return wheather the sentiment is positive , negative or neutral"]
    pros : Annotated[Optional[list[str]],"Mention all the pros mentioned"]
    cons : Annotated[Optional[list[str]],"Mention all the cons mentioned"]

structured_model = model.with_structured_output(review)

result = structured_model.invoke("Very terrible bad battery and i received damaged product the camera is decent but the software is very bad , doesnt com with latest android ")
print(result["summary"])
print(result["sentiment"])