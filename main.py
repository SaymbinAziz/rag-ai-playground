from dotenv import load_dotenv

from langchain_mistralai import MistralAIEmbeddings

from langchain_mistralai import ChatMistralAI

from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


embeddings_model = MistralAIEmbeddings()


vectorstore = Chroma(
    persist_directory="chroma-db",
    embedding_function=embeddings_model
)


retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)


llm = ChatMistralAI(model="mistral-small-2506")


prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
        """You are a helpful AI assistant.
        
Use ONLY the provided context to answer the question.  

If the answer is not present in the context,
Say: "I could not find the answer in the document."
"""),
        ("human",
        """Context:
{context}

Question:
{question}
""")
    ]
)


print("RAG System Created")
print("Press 0 to exit")

while True:

    query = input("You: ")

    if query == "0":
        break

    docs = retriever.invoke(query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    final_prompt = prompt.invoke({
        "context": context,
        "question": query
    })

    response = llm.invoke(final_prompt)

    print(f"\nAI: {response.content}")



    """
    output:
    You: You can tell me about the Word2Vec framework

AI: The Word2Vec framework is a method for generating word embeddings, which was pioneered by Mikolov et al. It includes two main strategies for generating embeddings:

1. **Continuous Bag of Words (CBOW) model**: This model uses the context words to predict the target word. It treats the full context as one input and creates an embedding from it to predict the target word. This strategy works best for smaller datasets.

2. **Skip-Gram model**: This model does the inverse of CBOW, taking the target word as an input and predicting the context words. It is particularly useful for larger datasets.

Word2Vec is not a deep machine learning model but is discussed for its strategy of finding embeddings, which is similar to the autoencoder framework and the Skip-Gram model discussed in other contexts. The framework includes modifications for performance and is used to produce word embeddings in practice.

Additionally, the Google News dataset, which includes vectors for 3 million words and phrases trained on roughly 100 billion words, can be used with the Word2Vec framework. These vectors can be loaded into memory using the gensim Python package.
"""
# # from dotenv import load_dotenv
# # from langchain_mistralai import ChatMistralAI
# # from langchain_community.document_loaders import PyPDFLoader
# # # from langchain_community.document_loaders import TextLoader
# # from langchain_core.prompts import ChatPromptTemplate  
# # load_dotenv()   
  
# # # data = PyPDFLoader("./document_loader/notes.txt")

# # data = PyPDFLoader("./document_loader/deeplearning.pdf")

# # # data = TextLoader("./document_loader/notes.txt")

# # # data = PyPDFLoader("./document_loader/deeplearning.pdf")  

# # docs = data.load()

# # model = ChatMistralAI(model="mistral-small-2506")

# # template =  ChatPromptTemplate.from_messages(
# #     [
# #         ("system", "You are a AI that summarizes the text."),
# #         ("human", "{data}")
# #     ]
# # )

# # # prompt = template.format_prompt(data=docs[0].page_content)

# # prompt = template.format_prompt(data=docs)

# # result = model.invoke(prompt)

# # print(result.content) 





# # from dotenv import load_dotenv
# # from langchain_mistralai import ChatMistralAI
# # from langchain_community.document_loaders import PyPDFLoader
# # from langchain_text_splitters import RecursiveCharacterTextSplitter
# # from langchain_core.prompts import ChatPromptTemplate  
# # load_dotenv()   
  
# # # data = PyPDFLoader("./document_loader/notes.txt")

# # data = PyPDFLoader("./document_loader/deeplearning.pdf")

# # # data = TextLoader("./document_loader/notes.txt")

# # # data = PyPDFLoader("./document_loader/deeplearning.pdf")  

# # docs = data.load()

# # splitter = RecursiveCharacterTextSplitter(
# #     chunk_size = 100,
# #     chunk_overlap = 20
# # )

# # chunks = splitter.split_documents(docs)

# # model = ChatMistralAI(model="mistral-small-2506")

# # template =  ChatPromptTemplate.from_messages(
# #     [
# #         ("system", "You are a AI that summarizes the text."),
# #         ("human", "{data}")
# #     ]
# # )

# # # prompt = template.format_prompt(data=docs[0].page_content)

# # prompt = template.format_prompt(data=docs)

# # result = model.invoke(prompt)

# # print(result.content) 

# # # print(len(chunks))

# # # print(chunks[0].page_content)



# from dotenv import load_dotenv
# from langchain_mistralai import ChatMistralAI
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_core.prompts import ChatPromptTemplate  
# load_dotenv()   
  
# # data = PyPDFLoader("./document_loader/notes.txt")

# data = PyPDFLoader("./document_loader/deeplearning.pdf")

# # data = TextLoader("./document_loader/notes.txt")

# # data = PyPDFLoader("./document_loader/deeplearning.pdf")  

# docs = data.load()

# splitter = RecursiveCharacterTextSplitter(
#     chunk_size = 100,
#     chunk_overlap = 20
# )

# chunks = splitter.split_documents(docs)

# model = ChatMistralAI(model="mistral-small-2506")

# template =  ChatPromptTemplate.from_messages(
#     [
#         ("system", "You are a AI that summarizes the text."),
#         ("human", "{data}")
#     ]
# )

# # prompt = template.format_prompt(data=docs[0].page_content)

# prompt = template.format_prompt(data=docs)

# result = model.invoke(prompt)

# print(result.content) 


from dotenv import load_dotenv

from langchain_mistralai import MistralAIEmbeddings

from langchain_mistralai import ChatMistralAI

from langchain_chroma import Chroma

from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


embeddings_model = MistralAIEmbeddings()


vectorstore = Chroma(
    persist_directory="chroma-db",
    embedding_function=embeddings_model
)


retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 10,
        "lambda_mult": 0.5
    }
)


llm = ChatMistralAI(model="mistral-small-2506")


prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
        """You are a helpful AI assistant.
        
Use ONLY the provided context to answer the question.  

If the answer is not present in the context,
Say: "I could not find the answer in the document."
"""),
        ("human",
        """Context:
{context}

Question:
{question}
""")
    ]
)


print("RAG System Created")
print("Press 0 to exit")

while True:

    query = input("You: ")

    if query == "0":
        break

    docs = retriever.invoke(query)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    final_prompt = prompt.invoke({
        "context": context,
        "question": query
    })

    response = llm.invoke(final_prompt)

    print(f"\nAI: {response.content}")



    """
    output:
    You: You can tell me about the Word2Vec framework

AI: The Word2Vec framework is a method for generating word embeddings, which was pioneered by Mikolov et al. It includes two main strategies for generating embeddings:

1. **Continuous Bag of Words (CBOW) model**: This model uses the context words to predict the target word. It treats the full context as one input and creates an embedding from it to predict the target word. This strategy works best for smaller datasets.

2. **Skip-Gram model**: This model does the inverse of CBOW, taking the target word as an input and predicting the context words. It is particularly useful for larger datasets.

Word2Vec is not a deep machine learning model but is discussed for its strategy of finding embeddings, which is similar to the autoencoder framework and the Skip-Gram model discussed in other contexts. The framework includes modifications for performance and is used to produce word embeddings in practice.

Additionally, the Google News dataset, which includes vectors for 3 million words and phrases trained on roughly 100 billion words, can be used with the Word2Vec framework. These vectors can be loaded into memory using the gensim Python package.
"""
