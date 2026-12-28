from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()

model = ChatOpenAI(model= 'gpt-5.4', temperature=0.3, max_completion_tokens=600)

prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({'topic': '9/11 Bombay blast'})

console = Console()
console.print(Markdown(result))

chain.get_graph().print_ascii()