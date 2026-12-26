from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, get_buffer_string
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()
model = ChatOpenAI(model= 'gpt-5.4', temperature=0.3, max_completion_tokens= 300)

messages = [
    SystemMessage(content= 'You are a Helpful assistant\n'),
    HumanMessage(content= '\nTell me about Langchain\n')
]

result = model.invoke(messages)
messages.append(AIMessage(content=result.content))

console = Console()
formatted_messages = get_buffer_string(messages)
console.print(Markdown(formatted_messages))