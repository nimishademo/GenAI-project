# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI

# load_dotenv()

# llm = ChatOpenAI(
#     model="gpt-4.1",
#     temperature=0
# )

# response = llm.invoke("explain python")

# print(response.content)


#######prompt#########

# from langchain_core.prompts import PromptTemplate
# prompt = PromptTemplate.from_template('summarize {topic} in {emotion} tone')
# print(prompt.format(topic='Cricket', length='fun'))

import langchain

print (langchain.__version__)