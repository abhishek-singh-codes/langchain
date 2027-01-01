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
    HumanMessage("Multiply 9 and 2, then add 50 to the result. Use tools for both calculations.")
]

# Agent loop 

while True:

    response = llm.invoke(messages)

    messages.append(response)

    #stop this loop if no tool call required 
    if not response.tool_calls:
        print(response.content)
        break

    # Ececute all tool calls 
    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        if tool_name == "multiply":
            result = multiply(**tool_args)

        elif tool_name == "add":
            result = add(**tool_args)

        messages.append(
            ToolMessage(
                content= str(result),
                tool_call_id=tool_call["id"]
            )
        )
