# from langchain_huggingface import chatHuggingFace ,HuggingFaceEndpoint
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate

# load_dotenv()

# llm=HuggingFaceEndpoint(
#     repo_id="TinyLlama/TinyLlama-1.18-chat-v1.0",
#     task ="text-generation"
# )
# model =chatHuggingFace(llm=llm)

# #1st prompt -->  detailed report

# template1 =PromptTemplate(
#     template="write a detailed report on {topic}",
#     input_variables=['topic']
# )

# ###2nd prompt ---> summary

# template2 = PromptTemplate(
#     template="write a 5 line summary on t he following text. /n {text}",
#     input_variables=['text']
# )

# prompt1=template1.invoke('topic':'black hole')

# result =model.invoke(prompt1)

# prompt2 = template2.invoke({'text':result.content})

# result1 = model.invoke(prompt2)

# print(result1.content)

####with chat open AI

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()


model =ChatOpenAI()

#1st prompt -->  detailed report

template1 =PromptTemplate(
    template="write a detailed report on {topic}",
    input_variables=['topic']
)

###2nd prompt ---> summary

template2 = PromptTemplate(
    template="write a 5 line summary on t he following text. /n {text}",
    input_variables=['text']
)

prompt1=template1.invoke({'topic':'black hole'})

result =model.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})

result1 = model.invoke(prompt2)

print(result1.content)
