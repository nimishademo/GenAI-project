from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pprint import pprint

load_dotenv()

model= ChatOpenAI(model="gpt-4o-mini")

template ="""
   Give me a detailed info on {Topic}.
"""

prompt =PromptTemplate(
    template= template,
    input_variables=['Topic'],
    validate_template=True
)

parser =StrOutputParser()

chain = prompt | model | parser

response = chain.invoke({"Topic":"Marks Zukerberg"})

pprint(response)