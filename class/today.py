# from langchain_openai import ChatOpenAI,OpenAIEmbeddings
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from typing import TypedDict,Literal,Annotated
# from pydantic import BaseModel,Field
# from langchain_core.runnables import RunnableParallel
# from langchain_core.runnables  import RunnableBranch
# from langchain_core.tools import tool
# from langchain.agents import create_agent

# load_dotenv()

# model =ChatOpenAI(model="gpt-4o-mini")

# parser =StrOutputParser()

# response =model.invoke("capital of india")

# print(response.content)

# #text ="My name is nimisha"

# docuument =document = [
#    "My name is nimisha."
#      "I love dancing"

# ]
# embedding=OpenAIEmbeddings(model="text-embedding-3-small",
#     dimensions=5)

# #vector = embedding.embed_query(text)

# vector =embedding.embed_documents(document)

# print(vector)

#################

# template ="""
# Give me detailed info on {topic}.
# """

# prompt =PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# chain= prompt | model |parser

# response = chain.invoke({"topic":"Narendra modi"})

# print(response)

#####################################################

# class Person(TypedDict):
#     Name:Annotated[str,"person name"]
#     age :Annotated[int,"person age"]
#     profession : Annotated[str,"person profession"]
#     gender :Literal["Male","Female"]

# structured_model =model.with_structured_output(Person)

# template ="""
# Give me detailed info on {topic}.
# """

# prompt =PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# chain= prompt | structured_model

# response = chain.invoke({"topic":"Narendra modi"})

# print(response)
# print(response["age"])

###################################################
# class Person(BaseModel):
#      Name :str =Field (description="person name")
#      age : int =Field(description="person age")
#      profession : str =Field(description="person profession")

# structured_model =model.with_structured_output(Person)

# template ="""
# Give me detailed info on {topic}.
# """

# prompt =PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# chain= prompt | structured_model

# response = chain.invoke({"topic":"Narendra modi"})

# print(response)
# print(response.age)

###########################################################

# template ="""
#         Give me detailed info on {topic}.
#  """

# prompt =PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# template1 ="""
#  Extract 5 points from the {text}
# """

# prompt1 =PromptTemplate(
#     template=template1,
#     input_variables=["text"],
#     validate_template=True
# )

# chain = prompt |model|parser|prompt1|model|parser

# response=chain.invoke({"topic":"mark zukerberg"})

# print(response)

# print(chain.get_graph().print_ascii())

########################################################
# review = """
# The mobile phone has an excellent camera and battery life.
# However, the phone gets heated while gaming.
# """
# prompt1 =PromptTemplate(
#     input_variables=["review"],
#     template="Analyze the sentiment of this product review: {review}"
# )

# prompt2 =PromptTemplate(
#     input_variables=["review"],
#     template="Identify the advantages of this product: {review}"
# )

# prompt3 =PromptTemplate(
#     input_variables=["review"],
#     template="Identify the disadvantages of this product: {review}"
# )

# chain =RunnableParallel(
#     sentiment = prompt1 | model |parser,
#     advantage = prompt2 |model |parser,
#     disadvantage = prompt3 | model |parser
# )

# response = chain.invoke({"review":review})

# print(response)

# print(chain.get_graph().print_ascii())

########################################

# sentiment_prompt = PromptTemplate(
#     input_variables=["review"],
#     template="""
#      Analyze the customer review.

#     Reply with only one word:
#     positive, negative, or neutral.{review}
# """
# )

# sentiment_chain = sentiment_prompt | model |parser

# positive_prompt =PromptTemplate(
#     input_variables=["review"],
#     template="""Write a thank-you message for this review: {review}"""
# )

# negative_prompt =PromptTemplate(
#     input_variables=["review"],
#     template="""Apologize to the customer for this review: {review}"""
# )

# neutral_prompt =PromptTemplate(
#     input_variables=["review"],
#     template="Write a polite response for this review: {review}"

# )

# positive_chain = positive_prompt | model | parser
# negative_chain = negative_prompt | model |parser
# neutral_chain = neutral_prompt | model | parser

# conditional_chain =RunnableBranch(
#     (lambda x : x["sentiment"] == "positive" ,positive_chain),
#     (lambda x :x["sentiment"] == 'negative',negative_chain),
#     negative_chain
# )

# review = "The product is not good. Not like it!"

# sentiment = sentiment_chain.invoke({
#    "review": review
# })

# print(sentiment)

# result =conditional_chain.invoke({
#     "review":review,
#     "sentiment": sentiment.strip().lower()
# })
# print(result)

#######################################

# @tool
# def addition(a:int,b:int)->int:
#     "This is used for adding two numbers"
#     return(a+b)
# print(addition.invoke({"a":10,"b":20}))

# print(addition.name)
# print(addition.args)
# print(addition.description)

###################################
# @tool
# def addition(a:int,b:int)->int:
#     "This is used for adding two numbers"
#     return(a+b)

# def multiply(a:int,b:int)->int:
#     "This is used for multiply two numbers"
#     return(a*b)

# tools=[addition,multiply]

# agent =create_agent(
#     model=model,
#     tools=tools,
#     system_prompt="You are a helpful math assistant. Use the available tools for calculations"
# )

# response =agent.invoke({
#  "messages":[{"role":"user","content": "What is 25 multiplied by 4?"}]
# })



# print(response["messages"][-1].content)

##########################################
from langchain_openai import OpenAIEmbeddings,ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
import warnings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
warnings.filterwarnings('ignore')

load_dotenv()

model =ChatOpenAI(model="gpt-4o-mini",temperature=0)

parser = StrOutputParser()

embedding = OpenAIEmbeddings()

loader=PyPDFLoader("NIPS-2017-attention-is-all-you-need-Paper.pdf")
doc =loader.load()

text_splitter =RecursiveCharacterTextSplitter(chunk_size =1000 ,chunk_overlap = 200)
chunks=text_splitter.split_documents(doc)

vec = embedding.embed_documents(chunks[0].page_content)

vec_db = Chroma.from_documents(
    documents=doc,
    embedding=embedding
)
retreiver = vec_db.as_retriever(
    search_type="similarity",
    search_kwargs= 3
)
question ="what is self attention"

res=  retreiver.invoke(question)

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