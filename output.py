from dotenv import load_dotenv, find_dotenv
import os
from agents import AsyncOpenAI, OpenAIChatCompletionsModel,Agent, Runner, ModelSettings
from pydantic import BaseModel




load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)



class WeatherOutput(BaseModel):
    city: str
    temperature: float
    condition: str



agent = Agent(
    "weatherAgent",
    instructions="Provide weather info in structured format",
    model=model,
    model_settings=ModelSettings(temperature=0.7),
   output_type=WeatherOutput  
)


result = Runner.run_sync(agent, "what is the weather of karachi?")
print(result.final_output)