from dotenv import load_dotenv, find_dotenv
import os
from agents import set_tracing_disabled, OpenAIChatCompletionsModel, RunConfig, ModelSettings
from openai import AsyncOpenAI

# set_tracing_disabled(True)
load_dotenv(find_dotenv(), override=True)

api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')
# openai_api_key = os.get.env('OPENAI_API_KEY')

client = AsyncOpenAI(api_key=api_key,base_url=base_url)
model = OpenAIChatCompletionsModel(model=model_name, openai_client=client)


config = RunConfig(
    model=model,
    model_provider=client,
    model_settings=ModelSettings(temperature=0.9)
)