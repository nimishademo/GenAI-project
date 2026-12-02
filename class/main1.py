from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel,Field
from typing import TypedDict,Annotated,Literal
from langchain_core.runnables import RunnableParallel
from pprint import pprint


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

parser =StrOutputParser()

# response=model.invoke("capital of India")

# print(response.content)

# #text ="My name is nimisha"

# document = [
#     "My name is nimisha."
#     "I love dancing"
# ]

# embedding=OpenAIEmbeddings(model="text-embedding-3-small",
#     dimensions=10)

# #vector =embedding.embed_query(text)

# vector =embedding.embed_documents(document)

# print(vector)

# template ="""
# Describe the info for {topic}.
# """

# prompt= PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True

# )

# parser =StrOutputParser()

# chain =prompt|model|parser

# response =chain.invoke ({"Topic":"Marks Zukerberg"})

# print(response)

############################

# class Person(TypedDict):
#     name:Annotated[str,"person name"]
#     age:Annotated[int,"person age"]
#     profession :Annotated[str,"person profession"]
#     gender : Literal ["male","female"]

# model = ChatOpenAI(model="gpt-4o-mini")

# structured_model= model.with_structured_output(Person)


# template ="""
# Describe the info for {topic}.
# """
 
# prompt= PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# chain = prompt | structured_model

# response = chain.invoke ({"topic":"Marks Zukerberg"})

# print(response)

# print(response["age"])

############################################

# model = ChatOpenAI(model="gpt-4o-mini")

# class Person(BaseModel):
#     name :str = Field (description = "person name")
#     age:int = Field(description ="person age")
#     profession :str =Field(description ="person profession")

# structured_model = model.with_structured_output(Person)


# template ="""
# Describe the info for {topic}.
# """
 
# prompt= PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# chain = prompt | structured_model

# response = chain.invoke({"topic":"Marks Zukerberg"})

# print(response)

#####################################################

# template ="""
# Give me detailed info on {topic}.
# """

# prompt =PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )

# template1 ="""
# Extract 5 main points from {text}.
#  """

# prompt1 =PromptTemplate(
#     template=template1,
#     input_variables=["text"],
#     validate_template=True
# )

# chain = prompt | model |parser |prompt1 |model |parser

# response = chain.invoke({"topic":"Marks Zukerberg"})

# print(response)

# print(chain.get_graph().print_ascii())

########################################################

# review = """
# The mobile phone has an excellent camera and battery life.
# However, the phone gets heated while gaming.
# """

# prompt1 = PromptTemplate(
#     input_variables=["review"],
#     template="Analyze the sentiment of this product review: {review}"
# )

# prompt2 = PromptTemplate(
#     input_variables=["review"],
#     template="Identify the advantages of this product: {review}"
# )

# prompt3 = PromptTemplate(
#     input_variables=["review"],
#     template="Identify the disadvantages of this product: {review}"
# )

# chain =RunnableParallel(
#     sentiment = prompt1 | model |parser ,
#     advantage =prompt2 | model |parser ,
#     disadvantage = prompt3 | model |parser
# )

# response = chain.invoke({"review":review})

# pprint(response)

# print(chain.get_graph().print_ascii())

#####################################################
# add= lambda a,b :a+b
# result= add(10,20)
# print(result)

# def check(age):
#     return age >  18
# result =check(25)
# print(result)

# check =lambda age :age > 18
# result =check(25)
# print(result)

def square(no):
    return no * no
result = square(5)
print(result)

square =lambda no : no * no
result = square(5)
print(result)













