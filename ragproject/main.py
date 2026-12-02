from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader,TextLoader,CSVLoader,Docx2txtLoader
from langchain_chroma import Chroma

load_dotenv()

model = model =ChatOpenAI(model="gpt-4o-mini")

parser = StrOutputParser()

embedding = OpenAIEmbeddings()

loaders = {
    "**/*.pdf": PyPDFLoader,
    "**/*.txt": TextLoader,
    "**/*.md": TextLoader,
    "**/*.docx": Docx2txtLoader,
    "**/*.csv": CSVLoader,
}
doc = []
for glob_pattern, loader_cls in loaders.items():
    loader = DirectoryLoader("C:/Users/Nikhil Mathur/Desktop/ragproject/document",
                        glob=glob_pattern,
                        loader_cls=loader_cls,
                        silent_errors=True  # Skips corrupted or unreadable files instead of crashing
    )
    doc.extend(loader.load())
#doc =loader.load()

text_splitter= RecursiveCharacterTextSplitter(chunk_size = 1000,chunk_overlap =200)

chunks =text_splitter.split_documents(doc)

vec_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding
)

retriever = vec_db.as_retriever(
    search_type ="similarity",
    search_kwargs ={"k":3}
)

question = "tell me about Nimisha"

res = retriever.invoke(question
                       )
context = "\n\n".join(
    doc.page_content for doc in res
)

template ="""
 Answer the question using only provided context.

 Context:{context}
 Question:{question}
 Answer:
"""

prompt =PromptTemplate(
    template=template,
    input_variables=["context","question"],
    validate_template=True
)

chain = prompt | model | parser

result = chain.invoke({"context":context,"question":question})

print("\n ----Final Answer---")

print(result)
