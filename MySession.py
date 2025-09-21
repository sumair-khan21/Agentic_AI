from agents import Agent, function_tool, SQLiteSession, Runner, ModelSettings
import asyncio
from my_config import config


@function_tool
def get_weather(city:str)->str:
    return f"the weather of {city} is rainy"

helper_agent = Agent(
    name="Helper_agent",
    instructions="You are the helper agent you can solve all the query",
    tools=[get_weather],
    model_settings=ModelSettings(tool_choice="none" )
)

async def main():
    my_session = SQLiteSession("mysession.12345", "my_conversation.db")
    prompt = input("Enter the prompt: ")
    res = await Runner.run(helper_agent, prompt, session=my_session, run_config=config)
    print("Final Output", res.final_output)

    prompt = input("Enter the prompt: ")
    res = await Runner.run(helper_agent, prompt, session=my_session, run_config=config)
    print("Final Output", res.final_output)
    print("Last Agent", res.last_agent)


if __name__ == "__main__":
    asyncio.run(main())

