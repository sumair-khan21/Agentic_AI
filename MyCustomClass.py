from dotenv import load_dotenv, find_dotenv
import os
from agents import Agent, Runner, ModelSettings,function_tool
from my_config import model
from pydantic import BaseModel

load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

class MathOutput(BaseModel):
    n1: int
    n2: int
    response: str = "Thanks"

    # Custom logic
    def detailed_response(self):
        return f"{self.n1} * {self.n2} = {int(self.response)}. Thanks!"

@function_tool
def add(n1:int, n2:int)->int:
    return f"The sum of two number is {n1 + n2}"

@function_tool
def multiply(n1:int, n2:int)->int:
    return f"The multiplication of two numbers is {n1 * n2}"


agent = Agent(
    name="mathAgent",
    instructions="you are a math agent, you are designed to solve math problems and provide the answer in a concise and easy to understand way.",
    model=model,
    output_type=MathOutput,
    tools=[add,multiply],
    model_settings=ModelSettings(tool_choice="auto", temperature=0.6, max_tokens=100),
    # tool_use_behavior="stop_on_first_tool"
    tool_use_behavior="run_llm_again"
)

res = Runner.run_sync(agent, "What is 20 * 20? give me detailed answer.")
print(res.final_output)