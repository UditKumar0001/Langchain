from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model='')

result = model.invoke('Tell me some offbeat places in Jharkhand?')

print(result.content)