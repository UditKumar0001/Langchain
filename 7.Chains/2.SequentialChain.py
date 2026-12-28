from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich.console import Console 
from rich.markdown import Markdown

load_dotenv()

model = ChatOpenAI(model='gpt-5.4', temperature=0.3, max_completion_tokens=600)

prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': 'Unemployment in India'})

console = Console()
console.print(Markdown(result))

chain.get_graph().print_ascii()

