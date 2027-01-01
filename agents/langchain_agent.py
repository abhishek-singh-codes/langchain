
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

load_dotenv()


def multiply(a: int, b: int) -> int:
    """Multiply two integer values."""
    return a * b


def add(a: int, b: int) -> int:
    """Add two integer values."""
    return a + b


llm = ChatOpenAI(model="gpt-5.6-sol")

agent = create_agent(
    model=llm,
    tools=[multiply, add],
    system_prompt="You are a math assistant. Always use tools for calculations."
)

response = agent.invoke({
    "messages": [
        HumanMessage(
            "Multiply 9 and 2, then add 50 to the result."
        )
    ]
})

print(response["messages"][-1].content)
