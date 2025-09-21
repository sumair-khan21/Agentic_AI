from dotenv import load_dotenv, find_dotenv
import os
from agents import AsyncOpenAI, OpenAIChatCompletionsModel,Agent, Runner, ModelSettings
import asyncio




load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)

simple_agent = Agent(
    name="Helper Agent",
    instructions="you are a helpful assistant that helps users with their queries.",
    model=model,
    model_settings=ModelSettings(temperature=1, max_tokens=500)
)

async def main():
    result = await Runner.run(
    simple_agent,
    "tell me 10 jokes",
)
    print(result.final_output)

asyncio.run(main())