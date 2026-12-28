from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-5.4', temperature=0.3, max_completion_tokens=600)

parser = JsonOutputParser()

# 1st prompt -> Detailed Report
template1 = PromptTemplate(
    template= 'Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

# prompt = template1.format()

# result = model.invoke(prompt)

# final_result = parser.parse(result.content)

chain = template1 | model | parser

result = chain.invoke({})

print(result)