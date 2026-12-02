from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from langchain_chroma import Chroma

# Step 1: Your source documents

Documents = [
    Document(page_content="LangChain helps developers build LLM applications easily"),
    Document(page_content="Chroma is a vector database optimized for LLM-based search"),
    Document(page_content="Embeddings convert text into high-dimensional vectors")
]

# Step 2: Initialize embeddings

embedding_model = OpenAIEmbeddings()

# Step 3: Create Chroma vector store in memory

vectorstore = Chroma.from_documents(
    documents=Documents,
    embedding=embedding_model,
    collection_name="my_collection"
)

# Step 4: Convert vectorstore into a retriever

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

query = "what is chroma used for"

results = retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"\n--- Result {i+1} ---")
    print(f"Content:\n{doc.page_content}")