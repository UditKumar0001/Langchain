from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id = "meta-models/Muse-Glimmer-1.5-30B",
    task= "text-generation",
    provider= "auto",
    huggingfacehub_api_token= os.getenv("HF_TOKEN")
)
model = ChatHuggingFace(llm=llm)

result = model.invoke("Offbeat places in Ladakh to visit in the month of March?")

print(result.content)