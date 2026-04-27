from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
from dotenv import load_dotenv
from langchain_core.documents import Document
load_dotenv()

docs =[
    Document(page_content="Python is widely used in artificial intelligence.", metadata={"source": "AI_Book"}),
    Document(page_content="Pandas is used for data analytics in Python ", metadata={"source": "Datascience_Book"}),
    Document(page_content="Neural networks are used in deep learning.", metadata={"source": "DeepLearning_Book"})
]

embedding_model = MistralAIEmbeddings()


vector_store = Chroma.from_documents(
    documents=docs,
    embedding=embedding_model,
    persist_directory="chroma-db"
)

results=vector_store.similarity_search("What is used for data analytics", k=2)

for r in results:
    print(r.page_content)
    print(r.metadata)

#Similarity search strategy retrieves documents based on their relevance to the query. It ranks documents by their similarity to the query, often using cosine similarity or other distance metrics. This approach focuses on finding documents that are most closely related to the query, which can be effective for retrieving highly relevant information but may miss out on diverse perspectives.

retriver = vector_store.as_retriever()

docs =retriver.invoke("Explain deep learning")

for d in docs:
    print(d.page_content)
    print(d.metadata)
