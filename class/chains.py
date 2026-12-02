from langchain_openai import ChatOpenAI,OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from pprint import pprint

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

parser =StrOutputParser()

# template ="""
# Give me detailed info on {topic}.
# """

# prompt = PromptTemplate(
#     template=template,
#     input_variables=["topic"],
#     validate_template=True
# )



# template1 = """
#  Extract 5 key points from the {text}
# """

# prompt1 = PromptTemplate(
#     template = template1,
#     input_variables=["text"],
#     validate_template=True
# )

# chain= prompt | model | parser | prompt1 | model | parser

# response =chain.invoke({"topic":"Narendra Modi"})

# print(response)

# print(chain.get_graph().print_ascii())

#######################################################

review = """
The mobile phone has an excellent camera and battery life.
However, the phone gets heated while gaming.
"""

# Chain 1: Sentiment Analysis
prompt1 = PromptTemplate(
    input_variables=["review"],
    template="Analyze the sentiment of this product review: {review}"
)

prompt2 = PromptTemplate(
    input_variables=["review"],
    template="Identify the advantages of this product: {review}"
)

prompt3 = PromptTemplate(
    input_variables=["review"],
    template="Identify the disadvantages of this product: {review}"
)

chain = RunnableParallel(
    sentiment = prompt1 | model | parser,
    advantage = prompt2 | model | parser,
    disadvantage = prompt3 | model | parser
)
response = chain.invoke({"review":review})

pprint(response)

# print(chain.get_graph().print_ascii())

######################conditional chain

sentiment_prompt = PromptTemplate(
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



