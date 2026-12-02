
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="TinyLlama/TinyLlama-1.18-chat-v1.0",
    task ="text-generation"
)
model =ChatHuggingFace(llm=llm)
parser= JsonOutputParser()
template= PromptTemplate(
      template="give me the name,age,city of fictional person \n(format_instruction)",
      input_variables=[],
      partial_variables={'format_instruction':parser.get_format_instructions()}
)

chain= template|model|parser

result =chain.invoke({})
# prompt=template.format()
# result=model.invoke(prompt)
# final_result =parser.parse(result.content)
print(result)