from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough
)
from langchain_core.output_parsers import StrOutputParser
from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
import os

load_dotenv()


class Models:
    def __init__(self):

        self.api_key = os.getenv("MODEL_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1"

        self.text_model = ChatOpenAI(
            model="google/gemma-4-31b-it:free",
            api_key=self.api_key,
            base_url=self.base_url
        )

        self.embedding_model = OpenAIEmbeddings(
            model="text-embedding-3-small",
            api_key=self.api_key,
            base_url=self.base_url
        )


model = Models()


def get_video_id(url):

    parsed = urlparse(url)

    if parsed.hostname == "youtu.be":
        return parsed.path[1:]

    if parsed.hostname in (
        "www.youtube.com",
        "youtube.com",
        "m.youtube.com"
    ):
        return parse_qs(parsed.query).get("v", [None])[0]

    return None


def format_docs(docs):
    return "\n".join(
        doc.page_content for doc in docs
    )



url = input("Enter YouTube URL: ")

video_id = get_video_id(url)

if not video_id:
    print("Invalid YouTube URL")
    exit()

# One collection per video
vector_store = Chroma(
    embedding_function=model.embedding_model,
    persist_directory="songs",
    collection_name=video_id
)

# Create embeddings only once
if vector_store._collection.count() == 0:

    print("\nCreating vector store...")

    try:

        yt_api = YouTubeTranscriptApi()

        transcript_list = yt_api.fetch(
            video_id=video_id,
            languages=["en"]
        )

    except TranscriptsDisabled:

        print("No transcript available.")
        exit()

    transcript = " ".join(
        chunk.text
        for chunk in transcript_list
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    chunks = splitter.create_documents(
        [transcript]
    )

    vector_store.add_documents(chunks)

    print("Embeddings created successfully.")

else:

    print("\nUsing existing vector store.")



retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2}
)

prompt = PromptTemplate(
    template="""
You are an expert song analyser.

Use the context below to answer the question.

Context:
{context}

Question:
{question}
""",
    input_variables=["context", "question"]
)

context_chain = RunnableParallel({
    "context": retriever | RunnableLambda(format_docs),
    "question": RunnablePassthrough()
})

parser = StrOutputParser()

main = (
    context_chain
    | prompt
    | model.text_model
    | parser
)

result = main.invoke("What is core idea of this song")
print(result)