from dotenv import load_dotenv
from langchain_nvidia_ai_endpoints import ChatNVIDIA

load_dotenv()

llm = ChatNVIDIA(model="nvidia/nemotron-3.5-super-vl-120b-a12b")

response = llm.invoke("Explain agentic AI in one simple line")

print(response.content)