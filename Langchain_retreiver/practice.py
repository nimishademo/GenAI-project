from dotenv import load_dotenv
from langchain_openai import ChatOpenAI,OpenAIEmbeddings,OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from typing import TypedDict,Annotated,Literal
from pydantic import BaseModel,Field
from pprint import pprint
from langchain_core.runnables import RunnableParallel

load_dotenv()

llm = OpenAI()

response = llm.invoke("what is the capital of india")

print("llm response:", response)

print('----------------------------------------------------------')

# model = ChatOpenAI()

# res = model.invoke("what is the capital of india")
# print("model response:", res)

# print(res.content)



# # #print(response.content)

# # template ="""
# #     explain about the {topic} in 200 words.
# # """

# # prompt =PromptTemplate(
# #     template=template,
# #     input_variables=['topic'],
# #     clear=True
# # )
# # model =ChatOpenAI()



# # parser =StrOutputParser()

# # chain =prompt | model |parser
# # response = chain.invoke({"topic":"capital of India"})

# # print(response)

# class Person(TypedDict):
#   name: Annotated[str, "Person Name"]
#   age : Annotated[int, "Person Age"]
#   Profession : Annotated[str,"Person profession"]

model =ChatOpenAI()

# structured_model = model.with_structured_output(Person,method="function_calling")

# template="""
#    information about the {topic}
# """
# prompt =PromptTemplate(
#   template=template,
#   input_variables=['topic'],
#   validate_template=True
# )

# chain= prompt | structured_model

# response= chain.invoke({"topic":"India"})

# print(response)


# class Person(BaseModel):
#   name :str = Field(description ="Person Name")
#   age :int= Field(description ="Person age")
#   Profession:str = Field(description ="Person profession")

# model =ChatOpenAI()

# structured_model = model.with_structured_output(Person,method="function_calling")

# template="""
#    information about the {topic}
# """
# prompt =PromptTemplate(
#   template=template,
#   input_variables=['topic'],
#   validate_template=True
# )

# chain= prompt | structured_model

# response= chain.invoke({"topic":"India"})

# print(response)

########################################
# parser =StrOutputParser()
# class Review(TypedDict):
#     sentiment : Literal["Positive","Negative","Neutral"]

# temp1 ="""
#   Analyse the sentiment of this review:
#   {review}
# """

# prompt1 =PromptTemplate(template=temp1,input_variables=['review'],
#                         validate_template=True
#                         )

# structured_model = model.with_structured_output(Review,method="function_calling")

# sentiment_chain =prompt1 |structured_model

# temp2 ="""
#   extract 3 important point from this review:
#   {review}
# """

# prompt2 =PromptTemplate(template=temp2,input_variables=['review'],
#                         validate_template=True
#                         )

# #structured_model = model.with_structured_output(Review,method="function_calling")

# point_chain =prompt2 |model |parser

# parallel_chain = RunnableParallel(
#     sentiment_chain=sentiment_chain,
#     point_chain=point_chain
# )

# result =parallel_chain.invoke({
#     "review":"The product is execellent.The battery lasts long,"
#               "but the charging speed could be better"

# })

# print(result)

# print(parallel_chain.get_graph().draw_ascii())