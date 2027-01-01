from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()

def multiply(a: int, b: int) -> int:
    '''Multiply two integer values'''
    return a * b

def add(a: int, b: int) -> int:
    '''Add two integer values'''
    return a  + b

llm = ChatOpenAI(model="gpt-5.6-sol").bind_tools(tools=[multiply, add])

response = llm.invoke(
    "Multiply 9 and 2"
)

tool_call = response.tool_calls[0]

tool_name = tool_call["name"]
tool_arg = tool_call["args"]

if tool_name == "multiply":
    result = multiply(**tool_arg)

elif tool_name == "add":
    result = add(**tool_arg)

print(result)

