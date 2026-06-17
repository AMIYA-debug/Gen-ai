from dotenv import load_dotenv
import os
from models.openaisdk import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("MODEL_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
messages = [
        { "role" : "user",
          "content": "How to plug in gemma4 in claude code"
        },
    ]

response = client.chat.completions.create(
    model="google/gemma-4-31b-it:free",
    messages=messages,
    max_tokens=100,
    temperature = 0
)

print(response.choices[0].message.content)