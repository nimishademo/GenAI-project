from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import warnings
warnings.filterwarnings('ignore')
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI()
judge_model = ChatOpenAI(model="gpt-4o-mini", temperature=0)
embedding = OpenAIEmbeddings()
parser = StrOutputParser()

loader = PyPDFLoader('NIPS-2017-attention-is-all-you-need-Paper.pdf')
doc = loader.load()

#for pages in doc:
    #print(pages.page_content)

text_splitter = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200)
chunks = text_splitter.split_documents(doc)

# for chunk in chunks:
#     print(chunk.page_content)

vec = embedding.embed_documents([
    chunks[0].page_content
])
print(vec)

vec_db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding
)

retriever = vec_db.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

question = "what is self attention"

res = retriever.invoke(question)
# print(len(res))
# for i, result in enumerate(res):
#     print(f"\n--- Result {i + 1} ---")
#     print(result.page_content)

# Evaluate retrieval quality using the self-attention chunks as the relevant set.
# retrieved_contents = {result.page_content for result in res}
# relevant_contents = {
#     chunk.page_content
#     for chunk in chunks
#     if "self" in chunk.page_content.lower() and "attention" in chunk.page_content.lower()
# }

# tp = len(retrieved_contents & relevant_contents)
# k = len(res)
# precision_at_k = tp / k if k else 0.0
# recall_at_k = tp / len(relevant_contents) if relevant_contents else 0.0

# print("\n--- Retrieval Metrics ---")
# print(f"Precision@{k}: {precision_at_k:.2f}")
# print(f"Recall@{k}: {recall_at_k:.2f}")

context = "\n\n".join(
    doc.page_content for doc in res
)


template="""
Answer the question using only the provided context.

Context:
{context}

Question:
{question}

Answer:
"""

prompt = PromptTemplate(template=template, input_variables=['context', 'question'], validate_template=True)

chain = prompt | model | parser

result = chain.invoke({"context":context, "question":question})

print("\n--- Final Answer ---")
print(result)

judge_model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

judge_template = """
You are an evaluator for a RAG system.

Evaluate the answer using the provided context.

Question:
{question}

Context:
{context}

Answer:
{answer}

Evaluate the answer on:

1. Correctness
2. Relevance
3. Faithfulness to the context

Give a score from 1 to 5 for each.

Also give a short explanation.
"""

judge_prompt = PromptTemplate(
    template=judge_template,
    input_variables=["question", "context", "answer"]
)

judge_chain = judge_prompt | judge_model | StrOutputParser()

evaluation = judge_chain.invoke({
    "question": question,
    "context": context,
    "answer": result
})

print("\n--- LLM Judge Evaluation ---")
print(evaluation)