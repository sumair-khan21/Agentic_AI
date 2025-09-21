from dotenv import load_dotenv, find_dotenv
import os
from agents import Agent,  AsyncOpenAI, OpenAIChatCompletionsModel,Agent, ModelSettings, ItemHelpers, Runner
from agents.run import AgentRunner
import asyncio




load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)


def get_weather(city:str)-> str:
    return f"The weather in {city} is sunny, 30C"

my_agent = Agent(
    name="weatherbot",
    instructions="You are a helpful assistant.",
    tools=[get_weather],
    model=model
)


# ye code work nhi karega kyun k AgentRunner kisi 3rd party library se lena hoga kyun k offical docs m ye class nhi simple runner ki class hy
runner = AgentRunner()

result = runner.run_sync(my_agent,"What is the weather in karachi?")

print("Final output", result.final_output)