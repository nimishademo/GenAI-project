# from typing import TypedDict
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv

# load_dotenv()

# model = ChatOpenAI(
#     model="gpt-4.1",
#     temperature=0
# )


# class Review(TypedDict):
#     summary: str
#     sentiment: str


# structured_model = model.with_structured_output(Review)

# result = structured_model.invoke(
#     "The hardware is great but the software feels bloated."
# )


# print(result)
# print(result['summary'])
# print(result['sentiment'])


################Annotated

from typing import TypedDict
from typing import Annotated
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="gpt-4.1",
    temperature=0
)


class Review(TypedDict):
    summary: Annotated[str,"A breif summary of the review"]

    sentiment: Annotated[str,"Return sentiment of the review either negative,positive"]


structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    "The hardware is great but the software feels bloated."
)


print(result)
print(result['summary'])
print(result['sentiment'])
