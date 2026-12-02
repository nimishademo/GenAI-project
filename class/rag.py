from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
import warnings
warnings.filterwarnings('ignore')


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini",temperature=0)

embedding =OpenAIEmbeddings()

parser = StrOutputParser()

loader =PyPDFLoader("NIPS-2017-attention-is-all-you-need-Paper.pdf")
doc=loader.load()

#print(doc)

text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000,chunk_overlap =200)
chunks=text_splitter.split_documents(doc)

vec =embedding.embed_documents(chunks[0].page_content)
#print(vec)

vec_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding
)

retriver = vec_db.as_retriever(
    search_type ="similarity",
    search_kwargs = {"k":3}
)

question ="what is self attention"

res= retriver.invoke(question)

context ="\n\n".join(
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

judge_model=ChatOpenAI(model="gpt-4o-mini",temperature=0)

judge_template = """
You are evaluator for a Rag system

Evaluate the answer using the provided context.

Question:
{question}

Context:
{context}

Answer:
{answer}

Evaluate the answer on:
1.Correctness
2.Relevance
3.Faithfulness to the context

Give a score from 1 to 5 for each
 give short explanation

"""

judge_prompt =PromptTemplate(
    template=judge_template,
    input_variables=["question","context","answer"]
)

judge_chain = judge_prompt | judge_model |parser

evaluation = judge_chain.invoke({
    "question":question,
    "context":context,
    "answer":result

})

print(evaluation)