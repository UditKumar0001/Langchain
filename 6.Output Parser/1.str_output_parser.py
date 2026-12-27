from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os 
from langchain_core.prompts import PromptTemplate

os.environ["HF_HOME"] = r"C:\Users\Lenovo\huggingface_cache"
os.makedirs(os.environ["HF_HOME"], exist_ok=True)

llm = HuggingFacePipeline.from_model_id(
    model_id= 'Qwen/Qwen2.5-1.5B-Instruct',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature = 0.7,
        max_new_tokens = 600
    )
)

model = ChatHuggingFace(llm = llm)

# 1st prompt -> Detailed Report
template1 = PromptTemplate(
    template= 'Write a detailed report on {topic}',
    input_variables=['topic']
)

# 2nd Prompt -> Summary
template2 = PromptTemplate(
    template= 'Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)

prompt1 = template1.invoke({'topic': 'Black hole'})

result = model.invoke(prompt1)

prompt2 = template2.invoke({'text': result.content})

result1 = model.invoke(prompt2)

print(result1.content)