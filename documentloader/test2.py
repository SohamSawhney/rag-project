from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader
splitter=CharacterTextSplitter(
    chunk_size=9,
    chunk_overlap=1,

)

data = TextLoader("documentloader/notes.txt")
docs = data.load()
chunks=splitter.split_documents(docs)
# print(len(chunks))


print(chunks)