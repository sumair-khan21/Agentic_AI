from dotenv import load_dotenv, find_dotenv
import os
from agents import Agent, Runner, ModelSettings, function_tool
from my_config import model

load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

@function_tool
def get_weather(city: str) -> str:
    return f"the current weather of {city} is cloudy"

# Agent level config set karo
weather_agent = Agent(
    name="weatherAgent",
    instructions="You are the weather agent handling all weather queries.",
    model=model,
    tools=[get_weather],
    model_settings=ModelSettings(
        temperature=0.3,
        tool_choice="auto"
    ),
    tool_use_behavior="run_llm_again"   # agar tu support karta ho, agent-level behavior
)

# Ab har run isi agent ke saath
response = Runner.run_sync(
    starting_agent=weather_agent,
    input="What is the weather of Quetta?"
)

print(response.final_output)
