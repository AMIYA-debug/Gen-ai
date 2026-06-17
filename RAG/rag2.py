import streamlit as st
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough,
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.messages import HumanMessage, AIMessage
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="YouTube  Analyser")
st.title(" YouTube video Analyser")

class Models:
    def __init__(self):
        self.api_key = os.getenv("MODEL_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1"

        self.text_model = ChatOpenAI(
            model="google/gemma-4-31b-it:free",
            api_key=self.api_key,
            base_url=self.base_url,
        )

        self.embedding_model = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=self.api_key,
            base_url=self.base_url,
        )

model = Models()
def get_video_id(url):
    parsed = urlparse(url)

    if parsed.hostname == "youtu.be":
        return parsed.path[1:]

    if parsed.hostname in (
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
    ):
        return parse_qs(parsed.query).get("v", [None])[0]

    return None

def format_docs(docs):
    return "\n".join(doc.page_content for doc in docs)

if "history" not in st.session_state:
    st.session_state.history = []

if "chain" not in st.session_state:
    st.session_state.chain = None

url = st.text_input("YouTube URL")

if st.button("Load Video"):

    video_id = get_video_id(url)

    yt_api = YouTubeTranscriptApi()

    transcript_list = yt_api.fetch(
        video_id=video_id,
        languages=["en"]
    )

    transcript = " ".join(
        chunk.text for chunk in transcript_list
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.create_documents([transcript])

    vector_store = Chroma(
        embedding_function=model.embedding_model,
        persist_directory="songs",
        collection_name=video_id,
    )

    if vector_store._collection.count() == 0:
        vector_store.add_documents(chunks)

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 2},
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert who explain the video and  explains the meaning in 5 points."
        ),
        MessagesPlaceholder("history"),
        (
            "human",
            "Context:\n{context}\n\nQuestion:\n{question}"
        ),
    ])

    context_chain = RunnableParallel({
    "context": retriever | RunnableLambda(format_docs),
    "question": RunnablePassthrough(),
    })

    context_chain = context_chain | RunnableLambda(
    lambda x: {
        **x,
        "history": st.session_state.history
    }
)

    chain = (
        context_chain
        | prompt
        | model.text_model
        | StrOutputParser()
    )

    st.session_state.chain = chain

    st.success("Video loaded successfully!")    
for msg in st.session_state.history:

    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    else:
        with st.chat_message("assistant"):
            st.write(msg.content)
if st.session_state.chain:

    user_input = st.chat_input(
        "Ask about the song..."
    )

    if user_input:

        with st.chat_message("user"):
            st.write(user_input)

        response = st.session_state.chain.invoke(
            user_input
        )

        with st.chat_message("assistant"):
            st.write(response)

        st.session_state.history.append(
            HumanMessage(content=user_input)
        )

        st.session_state.history.append(
            AIMessage(content=response)
        )                