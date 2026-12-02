from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from langchain_schema.runnable import RunnableParallel,RunnableBranch,RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from typing import Literal
load_dotenv()

model =ChatOpenAI()
parser =StrOutputParser()

class Feedback(BaseModel):
    sentiment :Literal['positive','negative'] =Field(description ='Give the sentiment of the feedback')

parser2 = PydanticOutputParser(pydantic_object=Feedback)
prompt1 =PromptTemplate(
    template= "classify the sentiment of the following feedback text positive or negative \n {"feedback"} \n {format_instuction}"
    input_variables=["feedback"]
    partial_variables={'format_instuction':parser2.get_format_instuctions()}
)
classifier_chain  =prompt1 |model|parser2

prompt2 =PromptTemplate(
    template='write an appropriate response positive feedback \n {feedback}',
    input_variables=["feedback"]
)

prompt3 =PromptTemplate(
    template='write an appropriate response negative feedback \n {feedback}',
    input_variables=["feedback"]
)

branch_chain =RunnableBranch(
    (lambda x:x.sentiment == 'positive',prompt2 |model|parser),
    (lambda x:x.sentiment == 'negative',prompt2 |model|parser),
    RunnableLambda(lambda x :"could not find sentiment")
)
chain =classifier_chain |branch_chain

print(chain.invoke({'feedbcak':'this is terrible phone'}))