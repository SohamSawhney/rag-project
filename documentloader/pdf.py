from langchain_community.document_loaders import PyPDFLoader

data=PyPDFLoader("documentloader/GRU.pdf")

docs=data.load()

print(len(docs))

print(docs[14])