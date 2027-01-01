from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()

def multiple(a: int, b: int) -> int:
    return a * b

def add(a: int, b: int) -> int:
    return a  + b

llm = ChatOpenAI(model="gpt-5.6-sol")

response = llm.invoke(
    "Multiply 9 and 2"
)

print(response.content)