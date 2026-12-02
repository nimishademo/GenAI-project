import os
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun

#from langchain.agents import create_react_agent,AgentExecutor
#from langchain import hub
from langchain.agents import create_agent

search_tool = DuckDuckGoSearchRun()

results = search_tool.invoke(" top news in india today")

print(results)

llm= ChatOpenAI()

llm.invoke('hi')


###step 2  pull the react prompt from langchain hub

prompt = hub.pull("hwchase17/react") # pulls the standard React agent prompt

###step 3 create teh react agent manully with the pulled prompt

agent =  create_react_agent(
    llm= llm,
    tools = [search_tool],
    prompt=prompt
)

###step 4 wrap it agent executor

agent_executor = AgentExecutor(
    agent =agent,
    tools=[search_tool],
    verbose= True

)

## Step 5 invoke

response=agent_executor.invoke({"input":"3 ways to reach delhi to goa"})

print(response)
