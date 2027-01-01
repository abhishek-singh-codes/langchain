from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, ToolMessage

from dotenv import load_dotenv


load_dotenv()

def multiply(a: int, b: int) -> int:
    '''Multiply two integer values'''
    return a * b

def add(a: int, b: int) -> int:
    '''Add two integer values'''
    return a  + b

llm = ChatOpenAI(model="gpt-5.6-sol").bind_tools(tools=[multiply, add])

# Maintain the message history
messages = [
    HumanMessage("Multiply 9 and 2")
]

response = llm.invoke(
    messages
)

# store the result of LLM
messages.append(response)

tool_call = response.tool_calls[0]

tool_name = tool_call["name"]
tool_arg = tool_call["args"]

if tool_name == "multiply":
    result = multiply(**tool_arg)

elif tool_name == "add":
    result = add(**tool_arg)

messages.append(
    ToolMessage(
        content=str(result),
        tool_call_id=tool_call["id"]
    )
)

final_response = llm.invoke(messages)

print(final_response.content)


