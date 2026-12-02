from langchain_openai import ChatOpenAI 
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI()

chat_hitory =[
   SystemMessage(content='You are a helpful AI assistant')
             ]

while True:
    user_input =input('You: ')
    chat_hitory.append(HumanMessage(content=user_input))
    if user_input == 'exit':
      break
    result=model.invoke(chat_hitory)
    chat_hitory.append(AIMessage(content=result.content))
    print("AI: ",result.content)

print(chat_hitory)