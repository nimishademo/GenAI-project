from langchain_openai import ChatOpenAI,OpenAIEmbeddings, OpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

response = model.invoke("Capital of India")

# print(response.content)

# text = "My Name is Nimisha"

embedding = OpenAIEmbeddings(model="text-embedding-3-small",
    dimensions=10)

# vector = embedding.embed_query(text)

# print(vector)/

documents = [
    "My name is Nimisha.",
    "I am learning Python.",
    "OpenAI develops artificial intelligence models.",
    "LangChain helps build applications using language models.",
    "I want to learn embedding techniques."
]

vector = embedding.embed_documents(documents)

print(vector)