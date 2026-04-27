# #Token based Chunk Tiktoken

# from  langchain_community.document_loaders import PyPDFLoader

# from langchain_text_splitters import TokenTextSplitter

# data = PyPDFLoader("./document_loader/GRU.pdf")

# docs = data.load()


# splitter = TokenTextSplitter(
#     chunk_size = 1000,
#     chunk_overlap=10 
# )

# chunks = splitter.split_documents(docs)

# #print(chunks[0])

# # print(len(chunks)) 

# print(chunks)

# # print(chunks[0].page_content)



#Recursive Character based Chunk    




from  langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

# data = PyPDFLoader("./document_loader/GRU.pdf")

data = PyPDFLoader("./document_loader/deeplearning.pdf")

docs = data.load()


splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap=10 
)

chunks = splitter.split_documents(docs)

#print(chunks[0])

# print(len(chunks)) 
print(chunks)

# print(chunks[0].page_content)
