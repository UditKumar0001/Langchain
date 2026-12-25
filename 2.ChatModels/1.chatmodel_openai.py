from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model= 'gpt-5.4', temperature=0.3, max_completion_tokens=600)

result = model.invoke("Suggest me some places in Himachal Pradesh to visit in February?")

print(result.content)

