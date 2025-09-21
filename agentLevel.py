from dotenv import load_dotenv, find_dotenv
import os
from agents import Agent, Runner, ModelSettings, function_tool
from my_config import model
import asyncio

load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')


@function_tool
def get_weather(city:str)->str:
    return f"The weather of {city} is cloudy"


general_agent = Agent(
    name="generalAgent",
    instructions="You are the helpful agent you can solve all the query",
    model=model,
    tools=[get_weather],
    model_settings=ModelSettings(temperature=0.8, tool_choice='none', max_tokens=120),
    tool_use_behavior="run_llm_again",
)

result = Runner.run_sync(general_agent, "What is the weather of al quoz give me the detail briffing about al quoz weather?")
print(result.final_output)