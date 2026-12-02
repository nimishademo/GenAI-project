# import os
# from langchain_openai import ChatOpenAI
# from langchain_core.tools import tool
# from langchain_core.messages import HumanMessage
# import requests
# from dotenv import load_dotenv
# load_dotenv()
# @tool

# def multiply(a: int,b:int) -> int:
#     """Given 2 numbers a and b this tool returns their product"""
#     return a*b

# print(multiply.invoke({'a':3,'b':4}))

# ###tool binding

# llm=ChatOpenAI()

# llm_with_tools=llm.bind_tools([multiply])


# llm_with_tools.invoke("can you multiply 3 with 10")

# print(llm_with_tools)


#########################

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

@tool
def multiply(a: int, b: int) -> int:
    """Given 2 numbers a and b this tool returns their product"""
    return a * b

print(multiply.invoke({'a':3,'b':4}))

# tool binding - FIXED
llm = ChatOpenAI(model="gpt-4o-mini") # <--- MUST add model
llm_with_tools = llm.bind_tools([multiply])

result = llm_with_tools.invoke("can you multiply 3 with 10") # <--- store result

print("\n--- This is what you want ---")
print(result) # <--- print result
print(result.tool_calls) # <--- print tool_calls list

#result.tool_calls[0]['args']

#multiply.invoke(result.tool_calls[0]['args'])

multiply.invoke(result.tool_calls[0])