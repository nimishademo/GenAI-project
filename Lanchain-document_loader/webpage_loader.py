from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
model =ChatOpenAI()

parser =StrOutputParser()
prompt =PromptTemplate(
    template="answer the following question \n {question} from the following text -\n {text}"
    input_variables=['text','question']
)


url="https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_7hz2t19t5c_e&adgrpid=155259815513&hvpone=&hvptwo=&hvadid=815461303151&hvpos=&hvnetw=g&hvrand=5480186022767449261&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9061708&hvtargid=kwd-10573980&hydadcr=14453_2462831&mcid=4c22dcdee2bf3a71b0b832c5c4ba9c17&hvocijid=5480186022767449261--&hvexpln=nav&gad_source=1"
loader=WebBaseLoader(url)

docs=loader.load()

chain =prompt|model|parser

print(chain.invoke({'question':'what is product we are talking about','text':docs[0].page_content}))