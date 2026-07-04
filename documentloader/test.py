from langchain_community.document_loaders import TextLoader
data=TextLoader("documentloader/notes.txt")
docs=data.load()

print(data)



# from langchain_community.document_loaders import TextLoader

# loader = TextLoader("documentloader/notes.txt")
# docs = loader.load()

# print(docs[0].page_content)