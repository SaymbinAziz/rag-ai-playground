from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("./document_loader/GRU.pdf")

docs = data.load()

# print(docs)

print(len(docs))

print(docs[14])
