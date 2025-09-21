from dotenv import load_dotenv, find_dotenv
import os
from agents import Agent, Runner, ModelSettings, function_tool, RunConfig
from my_config import model
import asyncio

load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')


@function_tool
def get_weather(city:str)->str:
    return f"the current weather of {city} is cloudy"

weather_agent = Agent(
    name="weatherAgent",
    instructions="you are the weather agent you can handle all the weather query.",
    model=model,
    tools=[get_weather]
)

# Run-level override
config = RunConfig(
    model_settings=ModelSettings(
        tool_choice="auto",  # force text-only reply
        tool_use_behavior="run_llm_again",
    )
)

response = Runner.run_sync(
    starting_agent=weather_agent,
    input="What is the weather os quetta?",
    run_config=config )
print(response.final_output)