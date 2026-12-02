from  langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding=OpenAIEmbeddings(
             model='text-embedding-3-large',
             dimensions=300
             )
document=[
    "virat kohli is an indian crickter",
    "MS dhoni is calm criketer",
    "Sachin Tendulkar is god of cricket",
    "Rohit Sharma is record breaking cricketer",
    "Jasprit bumrah is a bowler"
]

query ='tell me about viral kohli'

doc_embeddings = embedding.embed_documents(document)
query_embedding = embedding.embed_query(query)

scores=cosine_similarity([query_embedding],doc_embeddings)[0]

index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]
print(query)
print(document[index])
print("similarity score is :",score)