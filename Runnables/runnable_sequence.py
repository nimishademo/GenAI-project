from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

prompt = PromptTemplate(
    template="Write an article about {topic}",
    input_variables=["topic"]
)

model =ChatOpenAI()

parser =StrOutputParser()

chain = RunnableSequence(prompt,model,parser)

print(chain.invoke({'topic':'AI'}))

