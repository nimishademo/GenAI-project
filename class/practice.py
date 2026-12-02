# from langchain_openai import ChatOpenAI,OpenAIEmbeddings
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_core.runnables import RunnableParallel,RunnableBranch
# from pprint import pprint

# load_dotenv()

# model = ChatOpenAI(model="gpt-4o-mini")

# parser =StrOutputParser()

# prompt1 =PromptTemplate(
#     input_variables=["topic"],
#     template="Generate an attractive and catchy blog title about {topic}"
#     )

# prompt2 =PromptTemplate(
#     input_variables=["title"],
#     template="Write a blog of 200 words based on this title: {title}"
#     )

# prompt3 =PromptTemplate(
#     input_variables=["content"],
#     template="Summarize the following blog in 3 sentences: {content}"
#     )

# # chain = prompt1 | model | parser |prompt2 |model | parser |prompt3 |model |parser

# # response =chain.invoke({"topic":"Artificial Intelligence"})

# # print(response)

# chain1 = prompt1 | model | parser

# chain2 = prompt2 | model | parser

# chain3= prompt3 | model | parser

# # SEQUENTIAL EXECUTION

# topic = "Artificial Intelligence"

# # Execute Chain 1
# result1 = chain1.invoke({"topic": topic})

# # Execute Chain 2
# result2 = chain2.invoke({"title": result1})

# # Execute Chain 3
# result3 = chain3.invoke({"content": result2})

# print("\n 1. Blog Tile:")
# print(result1)

# print("\n2. BLOG CONTENT:")
# print(result2)

# print("\n3. BLOG SUMMARY:")
# print(result3)

# #print(chain.get_graph().print_ascii())

######################################################

# resume = """
# Name: Rahul Sharma

# Experience: 5 years in Software Testing.

# Skills:
# Python, Selenium, Playwright, API Testing,
# JMeter, Jira, SQL, Manual Testing.

# Education:
# B.Tech in Computer Science.

# Certifications:
# ISTQB Foundation Level.
# """

# prompt1 = PromptTemplate(
#     input_variables=["resume"],
#     template="Extract skill from {resume}"
# )

# prompt2 = PromptTemplate(
#     input_variables=["resume"],
#     template="Experience summary from {resume}"

# )

# prompt3 = PromptTemplate(
#     input_variables=["resume"],
#     template="Experience qualification from {resume}"

# )

# chain =RunnableParallel(
#     skill = prompt1 |model |parser ,
#     summary =  prompt2 |model |parser ,
#     qualification= prompt3 |model |parser
# )

# response =chain.invoke({"resume":resume})

# pprint(response)

# print(chain.get_graph().print_ascii())

#########################################################

# sentiment_prompt = PromptTemplate(
#     input_variables=["review"],
#     template="""
#      Analyze the customer review.

#     Reply with only one word:
#     positive, negative, or neutral.{review}
# """
# )

# sentiment_chain = sentiment_prompt | model | parser

# positive_prompt = PromptTemplate(
#     input_variables=["review"],
#     template="Write a thank-you message for this review: {review}"
# )

# negative_prompt = PromptTemplate(
#     input_variables=["review"],
#     template="Apologize to the customer for this review: {review}"
# )

# neutral_prompt = PromptTemplate(
#     input_variables=["review"],
#     template="Write a polite response for this review: {review}"

# )

# positive_chain = positive_prompt | model | parser
# negative_chain = negative_prompt | model | parser
# neutral_chain = neutral_prompt | model | parser

# conditional_chain =RunnableBranch(
   
#     (lambda x: x["sentiment"] == "positive", positive_chain),

#     (lambda x: x["sentiment"] == "negative", negative_chain),

#     neutral_chain
# )

# review = "The product is not good. Not like it!"

# sentiment = sentiment_chain.invoke({
#     "review": review
# })

# print(sentiment)

# result = conditional_chain.invoke({
#     "review": review,
#     "sentiment": sentiment.strip().lower()
# })

# print(result)

###################################################
# customer_support =PromptTemplate(
#     input_variables=["query"],
#     template="""
#     Analyze the customer query.

#     Classify it into only one category:
#     technical, payment, or account.

#     Customer query: {query}

#     Reply with only one category.
# """
# )
# customer_chain = customer_support | model | parser

# technical_prompt=PromptTemplate(
#     input_variables=["query"],
#     template="""
#     plese provide the technical support for the given {query}
# """
# )

# payment_prompt =PromptTemplate(
#     input_variables=["query"],
#         template="""
#         plese provide the payment support for the given {query}
#     """
# )

# account_prompt=PromptTemplate(
#     input_variables=["query"],
#             template="""
#             plese provide the account support for the given {query}
#         """
# )

# technical_chain= technical_prompt | model |parser

# payment_chain= payment_prompt | model | parser

# account_chain= account_prompt | model |parser

# conditional_chain = RunnableBranch(

#     (lambda x: x["customer"] == "technical",technical_chain),
#     (lambda x: x["customer"] ==  "payment",payment_chain),
#     account_chain
# )

# query = "My payment was deducted but the transaction failed."

# customer = customer_chain.invoke({"query":query})

# print("Customer support:", customer)

# result = conditional_chain.invoke({
#     "query":query,
#     "customer":customer.strip().lower()
# })

# print(result)

# ####################################################
from tools import tool

@tool
def add (a:int,b:int)->int:
    "This is used to add integers"
    return(a+b)
print(add.invoke({"a":10,"b":20}))
print(add.name)
print(add.args)
print(add.description)






