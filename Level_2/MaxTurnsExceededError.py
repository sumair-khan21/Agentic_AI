from pydantic import BaseModel
from agents import Runner, Agent, function_tool
from my_config import config
import asyncio
from typing import Optional




@function_tool
def add_members_to_whatsapp_group(member_name: str, group_name: str):
   """
   Add a new member to a specified WhatsApp group"""
   return f'{member_name} has been added to {group_name} group'

async def main():
    agent = Agent(
        name="assistant",
        instructions="You are a helpful assistant. Help the user with its queries.",
        tools=[add_members_to_whatsapp_group]
    )

    result = await Runner.run(
        agent,
        "Add Ali Jawwad to whatsapp group named Friends",
        run_config=config,
        max_turns=2
    )

    print("Final Answer",result.final_output)

if __name__ == "__main__":
    asyncio.run(main())



# How will Large Language Model behave?
# *
 
# Dropdown
# 5/5
# 1. LLM will give the desired output
# 2. LLM will raise a MaxTurnsExceededError
 
# 3. LLM will not call the tool
# 4. The LLM will hallucinate