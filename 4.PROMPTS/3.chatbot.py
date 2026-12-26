from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
load_dotenv()
model = ChatOpenAI(model= 'gpt-5.4', temperature=0.3)

chat_history = [
    SystemMessage(content= 'You are a helpful AI Assistant\n')
]
while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content= user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Verdodit AI: ", result.content)

print(chat_history)