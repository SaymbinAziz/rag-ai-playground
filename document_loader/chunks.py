# Chunks TEXT

from langchain_text_splitters import CharacterTextSplitter

from langchain_community.document_loaders import TextLoader

splitter = CharacterTextSplitter(
    separator="",
    chunk_size = 10,
    chunk_overlap = 1  
)

data = TextLoader("./document_loader/notes1.txt")

docs = data.load()

chunks = splitter.split_documents(docs)

for i in chunks:
    print(i.page_content)
    print()
    print()
    print()

# print(chunks)

# print(len(chunks))

# print(len(docs))

# print(docs)

