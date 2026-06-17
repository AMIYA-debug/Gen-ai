from langchain_openai import ChatOpenAI , OpenAIEmbeddings
from langchain_core.prompts import PromptTemplate , ChatPromptTemplate , MessagesPlaceholder
from langchain_core.runnables import RunnableParallel , RunnableLambda , RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from youtube_transcript_api import YouTubeTranscriptApi , TranscriptsDisabled
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.messages import HumanMessage , AIMessage
from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
import os 
load_dotenv()


class models:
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
model = models()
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
    context_text = "\n".join(doc.page_content for doc in docs)
    return context_text

url = input("Enter URL: ")
video_id = get_video_id(url)

try:
    yt_api = YouTubeTranscriptApi()
    transcript_list=yt_api.fetch(video_id=video_id,languages=["en"])
except TranscriptsDisabled:
    print("No transcript found") 


transcript = " ".join(chunk.text for chunk in transcript_list)
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 200,
    chunk_overlap = 50
)
chunks = splitter.create_documents([transcript])

vector_store = Chroma(
    embedding_function=model.embedding_model,
    persist_directory="songs",
    collection_name="song2"
)
vector_store.add_documents(chunks)


retriever= vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2 }
)
history = []
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert song analyser who tells the meaning in 5 points "),
    MessagesPlaceholder(variable_name="history"),
    ("human", "Context: {context}\n\n Question: {question}") 
])

context_chain = RunnableParallel({
    "context": retriever | RunnableLambda(format_docs),
    "question": RunnablePassthrough(),
    "history":RunnableLambda(lambda x : history)
})
parser = StrOutputParser()
main = context_chain | prompt | model.text_model | parser

print("==================Youtube song analyser=====================")
while True :
    user = input("You:")
    if user.lower() == "exit" :
        break
    result = main.invoke(user)
    print("AI:",result)
    history.append(HumanMessage(content=user))
    history.append(AIMessage(content=result))


print(history)
