from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import json
import os 


load_dotenv()

model = ChatOpenAI(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
json_schema = {
  "title": "review",
  "type": "object",
  "properties": {
    "theme": {
      "type": "array",
      "description": "The key theme of review in maximum 5 points",
      "items": {
        "type": "string"
      },
      "maxItems": 5
    },
    "summary": {
      "type": "string",
      "description": "Two line summary of the review"
    },
    "sentiment": {
      "type": "string",
      "description": "Find out the sentiment of the review",
      "enum": [
        "positive",
        "negative",
        "neutral"
      ]
    },
    "pros": {
      "type": [
        "array",
        "null"
      ],
      "description": "Mention all the pros mentioned in review in one line",
      "items": {
        "type": "string"
      }
    },
    "cons": {
      "type": [
        "array",
        "null"
      ],
      "description": "Mention all the cons mentioned in review in one line",
      "items": {
        "type": "string"
      }
    },
    "name": {
      "type": [
        "string",
        "null"
      ],
      "description": "Find the name who made the review"
    },
    "email": {
      "type": [
        "string",
        "null"
      ],
      "format": "email",
      "description": "Find out the email address given in the review"
    }
  },
  "required": [
    "theme",
    "summary",
    "sentiment"
  ],
}

structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke("Very terrible bad battery and i received damaged product the camera is decent but the software is very bad , doesnt com with latest android By - Amiya , email - amiya@gmail.com ")
print(result)