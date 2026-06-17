from langchain_community.retrievers import WikipediaRetriever

retriver= WikipediaRetriever(top_k_results=2,lang="en")
query = "geopolitical history of india and pakistan in pov of pakistan"
docs = retriver.invoke(query)

for i,doc in enumerate(docs):
    print(f"{i} : {doc.page_content}")