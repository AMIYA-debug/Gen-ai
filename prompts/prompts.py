from dotenv import load_dotenv
import streamlit as st
import os
from langchain_core.prompts import  load_prompt
from langchain_openai import ChatOpenAI , OpenAIEmbeddings

load_dotenv()

model = ChatOpenAI(
    model="google/gemma-4-31b-it:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

st.header("Research Tool")
topic = st.selectbox(
    "Select AI/ML Topic",
    [
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Computer Vision",
        "Reinforcement Learning"
    ]
)
explanation_type = st.selectbox(
    "Select Explanation Type",
    [
        "Code",
        "Math",
        "Simple"
    ]
)
level = st.selectbox(
    "Select Depth Level",
    [
        "Normal",
        "PhD Level"
    ]
)

template = load_prompt("prompts/template.json")

# prompt = template.invoke({
#     "paper_input" : topic ,
#     "exp" : explanation_type,
#     "lvl" : level
# })

if st.button("summarise"):
    chain = template | model 
    result = chain.invoke(
        {
           "paper_input" : topic ,
           "exp" : explanation_type,
           "lvl" : level
      }
    )
    st.write(result.content)


