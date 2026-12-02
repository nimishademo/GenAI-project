from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from pprint import pprint
from langchain_core.prompts import PromptTemplate
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field

load_dotenv()

class Person(TypedDict):
    name : Annotated[str, "person name"]
    age  : Annotated[int, "person age"]
    profession :Annotated[str, "person profession"]

model = ChatOpenAI(model="gpt-4o-mini")

structured_model = model.with_structured_output(Person)

template ="""
   Give me a detailed info on {Topic}.
"""

prompt =PromptTemplate(
    template= template,
    input_variables=['Topic'],
    validate_template=True
)



chain = prompt | structured_model

response = chain.invoke({"Topic":"Marks Zukerberg"})

pprint(response)

#print(response["age"])

print ("-------------------------------------------------")

class Person(BaseModel):
    name: str = Field(description="Person name")
    age: int = Field(description="Person age")
    profession: str = Field(description="Person profession")
    gender: Literal["male","female"]
    
model = ChatOpenAI(model="gpt-4o-mini")

structured_model = model.with_structured_output(Person)

template ="""
   Give me a detailed info on {Topic}.
"""

prompt =PromptTemplate(
    template= template,
    input_variables=['Topic'],
    validate_template=True
)



chain = prompt | structured_model

response1 = chain.invoke({"Topic":"Marks Zukerberg"})

pprint(response1)

print (response1.age)