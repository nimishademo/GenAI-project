from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_anthropic import ChatAnthropic
from langchain_schema.runnable import RunnableParallel
load_dotenv()

model1 =ChatOpenAI()

model2 =ChatAnthropic(model_name='claude')

prompt1 = PromptTemplate(
    template='Generate short and simple notes from the following text \n {text}',
    input_variables=['text']
)
prompt2 = PromptTemplate(
    template='Generate a 5 short answers from the following text \n {text}',
    input_variables=['text']
)

prompt3 =PromptTemplate(
    template='merge the provided notes and  quiz in single document \n notes ->{notes} and {quiz}',
    input_variables=['notes','quiz']
)

parser=StrOutputParser()

parallel_chain =RunnableParallel({
    'notes':prompt1 |model1 |parser,
    'quiz':prompt2|model2 |parser
})
merge_chain =prompt3 |model1|parser

chain =parallel_chain|merge_chain

text ="""

"""

result =chain.invoke({'text':'text'})

print(result)

