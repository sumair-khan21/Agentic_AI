from agents import Agent, Runner, ModelSettings
import asyncio
from my_config import config



helper_agent = Agent(
    name="Helper_agent",
    instructions="You are the helper agent you can solve all the query",
   
)

async def main():
    msg = input("Enter your query: ")
    res = await Runner.run(helper_agent, msg, run_config=config)
    print(res.final_output)

asyncio.run(main()) 