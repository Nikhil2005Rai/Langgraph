from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import asyncio

load_dotenv()


async def main():
    client = MultiServerMCPClient({
        "math": {
            "command": "python",
            "args": ["mathserver.py"], #Ensure correct absolute path
            "transport": "stdio"
        },
        "weather": {
            "url": "http://127.0.0.1:8000/mcp",
            "transport": "streamable_http"
        }
    })


    tools = await client.get_tools()
    model = ChatOllama(model="qwen3:8b")
    agent = create_agent(
        model,
        tools,
        system_prompt="You are a helpful assistant."
    )

    math_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is (3 + 5) * 12?"}]}
    )
    print("Math response: ", math_response['messages'][-1].content)

    weather_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "What is the weather of New Delhi?"}]}
    )

    print("Weather response: ", weather_response['messages'][-1].content)

asyncio.run(main())