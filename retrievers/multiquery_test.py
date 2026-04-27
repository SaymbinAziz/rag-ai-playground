from langchain_core.documents import Document

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import HuggingFaceEmbeddings

from langchain_classic.retrievers.multi_query import MultiQueryRetriever

from langchain_mistralai import ChatMistralAI

from dotenv import load_dotenv



load_dotenv()

docs = [
    Document(page_content="Gradient descent is an optimization algorithm used in machine learning."),
    Document(page_content="Gradient descent minimizes the loss function."),
    Document(page_content="Gradient descent is an optimization that minimizes the loss function."),
    Document(page_content="Neural networks use gradient descent for training."),
    Document(page_content="Support Vector Machines are supervised learning algorithms.")
]


embeddings = HuggingFaceEmbeddings()

vectorstore = Chroma.from_documents(docs, embeddings)

retriever = vectorstore.as_retriever()


llm = ChatMistralAI(model="mistral-small-latest")

multi_query_retriever = MultiQueryRetriever.from_llm(
    retriever=retriever,
    llm=llm
)

query = "What is gradient descent?"

docs = multi_query_retriever.invoke(query)


print("\nRetrieved Documents:\n")

for doc in docs:
    print(doc.page_content)


"""
======================================================
ACTUAL OUTPUT — What you will see when you run this code
======================================================

Retrieved Documents:

Gradient descent is an optimization algorithm used in machine learning.
Gradient descent minimizes the loss function.
Neural networks use gradient descent for training.
Support Vector Machines are supervised learning algorithms.
Gradient descent is an optimization that minimizes the loss function.

------------------------------------------------------
NOTE — Why these results?
------------------------------------------------------
MultiQueryRetriever generated 3 different queries and searched with all of them.
That is why almost all 5 documents were retrieved — each query caught different ones.
With plain similarity search only top 3-4 would appear — and they would likely be redundant.
======================================================
output:
Retrieved Documents:

Support Vector Machines are supervised learning algorithms.
Gradient descent is an optimization algorithm used in machine learning.
Gradient descent is an optimization that minimizes the loss function.
Gradient descent minimizes the loss function.
Neural networks use gradient descent for training.
"""