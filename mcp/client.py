from langchain_mcp_adapters.client import MultiServerMCPClient
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from pathlib import Path
import asyncio

load_dotenv()
BASE_DIR = Path(__file__).parent

async def main():
    clint = MultiServerMCPClient(
        {
            "math":{
                "command":"python",
                "args":[str(BASE_DIR / "mathserver.py")],
                "transport":"stdio"
            },
            "weather":{
                "url":"http://127.0.0.1:8000/mcp",
                "transport":"streamable_http"   
            }
        }
    )

    tools = await clint.get_tools()
    for tool in tools:
        print(tool.name)
    model = ChatGroq(model="openai/gpt-oss-120b")
    model_with_tools = model.bind_tools(tools)# Not needed
    agent = create_agent(
        model=model_with_tools,
        tools=tools
    )
    response = await agent.ainvoke({"messages":[{"role":"user","content":"give answer of (3*5)+30"}]})

    print("Math Response :",response["messages"][-1].content)

asyncio.run(main())



    
