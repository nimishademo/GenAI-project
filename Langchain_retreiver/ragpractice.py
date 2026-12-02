# from langchain_openai import ChatOpenAI,OpenAIEmbeddings
# from langchain.embeddings import Embeddings
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from dotenv import load_dotenv
# from langchain_chroma import Chroma
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# load_dotenv()
# model =ChatOpenAI()
# Embeddings =OpenAIEmbeddings()
# parser=StrOutputParser()

# loader =PyPDFLoader('NIPS-2017-attention-is-all-you-need-Paper.pdf')
# doc=loader.load()

# text_splitter=RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
# chunks = text_splitter.split_documents(doc)


# vec=Embeddings.embed_documents([
#     chunks[0].page_content
# ])


# vector_db =Chroma.from_documents(
#     documents=chunks,
#     embedding=Embeddings
# )
# retriever =vector_db.as_retriever(
#     search_type ='similarity',
#     search_kwargs ={'k':3}
# )


# question = "what is self attention"

# res = retriever.invoke(question)
# context = "\n\n".join(
#     doc.page_content for doc in res
# )

# template="""
# Answer the question using only the provided context.

# Context:
# {context}

# Question:
# {question}

# Answer:
# """

# prompt = PromptTemplate(template=template, input_variables=['context', 'question'], validate_template=True)

# chain = prompt | model | parser

# result = chain.invoke({"context":context, "question":question})

# print("\n--- Final Answer ---")
# print(result)

##############################################

from langchain.tools import tool

@tool

def addition(a:int,b:int)->int:
    """This is submission tool to add integer"""
    return (a+b)

print(addition.invoke({"a":2,"b":3}))
print(addition.name)
print(addition.args)
print(addition.description)