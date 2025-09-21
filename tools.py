from dotenv import load_dotenv, find_dotenv
import os
from agents import AsyncOpenAI, OpenAIChatCompletionsModel,Agent, Runner, ModelSettings


load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)




tool_agent = Agent(
    name="Helper Agent",
    instructions="you are a helpful assistant that helps users with their queries.",
    model=model,
)

resilt = Runner.run_sync(
    tool_agent,
    "tell me a joke",
)

print(resilt.final_output)