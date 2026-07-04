from dotenv import load_dotenv
from  langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data=PyPDFLoader("documentloader/GRU.pdf")
docs=data.load()
template=ChatPromptTemplate.from_messages(
    [
        ("system","you are a AI that summarizes text"),
        ("human","{data}")
    ]
)

model = ChatMistralAI(model="mistral-small-latest")
prompt=template.format_messages(data=docs)
result=model.invoke(prompt)
print(result.content)





