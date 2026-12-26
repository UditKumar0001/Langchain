from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os 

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

result = model.invoke("Places to visit in ladakh in winter?")

print(result.content)