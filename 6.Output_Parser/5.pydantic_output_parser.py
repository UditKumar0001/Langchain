from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model='gpt-5.4', temperature=0.3, max_completion_tokens=600)

class Person(BaseModel):

    name: str = Field(description='Name of the Person')
    age: int = Field(gt=18, description='Age of the Person')
    city: str = Field(description='Name of the city the person belongs to')

parser = PydanticOutputParser(pydantic_object= Person)

template = PromptTemplate(
    template='Generate the name, age and city of a fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

# prompt = template.invoke({'place': 'India'})

# result = model.invoke(prompt)

# final_result = parser.parse(result.content)
chain = template | model | parser
final_result = chain.invoke({'place': 'Jharkhand'})
print(final_result)