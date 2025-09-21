from agents import Agent, Runner, ModelSettings, function_tool, RunContextWrapper
import asyncio
from my_config import config
from dataclasses import dataclass


@dataclass
class UserInfo:
    name:str
    uid:int

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo])-> str:
    return f"User {wrapper.context.name} is 22 years old"

async def main():
    user_info = UserInfo(name="Sumair", uid="11")


    helper_agent = Agent[UserInfo](
        name="Helper_agent",
        instructions="Use fetch_user_age tool and always only say exactly what the tool return",
        tools=[fetch_user_age]
    )

    res = await Runner.run(starting_agent=helper_agent, input="What is the age of user?", context=user_info, run_config=config)

    print(res.final_output)

asyncio.run(main())