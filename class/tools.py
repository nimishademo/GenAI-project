# from langchain.tools import tool

# @tool
# def addition(a:int,b:int)-> int :
#     """This is tool used to add integers"""
#     return(a+b)

# print(addition.invoke({"a":2 ,"b":3}))

# print(addition.name)
# print(addition.args)
# print(addition.description)

from langchain_openai import ChatOpenAI
from langchain.tools import tool
from  dotenv import load_dotenv
from  langchain.agents import create_agent

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

# @tool
# def addition(a:int,b:int)->int:
#     "This tool is used to add two numbers "
#     return(a+b)
# #print(addition.invoke({"a":10,"b":20}))

# @tool
# def multiply(a:int,b:int)->int:
#     "This tool is used to multiply two numbers "
#     return(a*b)

# tools=[addition,multiply]

# agent =create_agent(
#     model = model,
#     tools=tools,
#     system_prompt="You are a helpful math assistant. Use the available tools for calculations."
# )

# response = agent.invoke({
#  "messages": [
#         {"role": "user", "content": "What is 25 multiplied by 4?"}
#     ]
# })

# print(response["messages"][-1].content)

##############################################
@tool 

def generate_tc(requirement:str)-> str:
    """Generate basic positive and negative test cases for a requirement."""
    return  f"""
    Requirement: {requirement}

    Positive Test Cases:
    1. Verify valid input.
    2. Verify successful submission.

    Negative Test Cases:
    1. Verify empty input.
    2. Verify invalid input.
    3. Verify incorrect input format.
    """

def bug_severity(bug_desc:str)->str:
    """Classify a bug into Critical, High, Medium or Low severity."""
    description = bug_desc.lower()

    if "application crash" in description or "payment failure" in description:
        return "Critical"

    elif "login failure" in description:
        return "High"

    elif "incorrect message" in description:
        return "Medium"

    else:
        return "Low"

tools =[generate_tc,bug_severity]

agents=create_agent(
    model=model,
    tools=tools,
    system_prompt="""
    You are an experienced QA testing assistant.
    Use the available tools to generate test cases
    and classify bug severity.
    Explain the results clearly.
    """
)
response =agents.invoke({
    'messages':[{"role":"user","content":"Classify this bug: Application crash during payment"}]

})

print(response["messages"][-1].content)