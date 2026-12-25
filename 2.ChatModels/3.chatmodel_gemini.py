from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown

load_dotenv()

model = ChatGoogleGenerativeAI(model= 'gemini-helium')

result = model.invoke("Suggest me some offbeat places in Jharkhand?")

console = Console()
console.print(Markdown(result.text))