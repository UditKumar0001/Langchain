from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_classic.schema.runnable import RunnableSequence
from rich.console import Console
from rich.markdown import Markdown 

load_dotenv()

model = ChatOpenAI(model='gpt-5.4', temperature= 0.7, max_completion_tokens=1200)

prompt1 = PromptTemplate(
    template='Write a reason for the {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following in brief of the - {text}',
    input_variables= ['text']
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

result = chain.invoke({'topic': 'one sided love and after confessing my feelings to her, she told me that she is not ready for commitments right now'})

console = Console()

console.print(Markdown(result))