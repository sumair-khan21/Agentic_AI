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
def add(num1:int, num2:int)-> int:
    return f"add the two numbers {num1 + num2}"


@function_tool
def subtract(num1:int, num2:int)-> int:
    return f"Subtract the two numbers {num1 - num2}"


@function_tool
def divide(num1:int, num2:int)-> int:
    return f"divide the two numbers {num1 / num2}"


@function_tool
def multiply( num1:int, num2:int)-> int:
    return f"multiplay the two numbers {num1 * num2}"

math_agent = Agent(
    name="mathAgent",
    instructions="you are the math agent you can solve all the queries about math",
    model=model,
    tools=[add,subtract,multiply,divide],
    tool_use_behavior="run_llm_again",
    # model_settings=ModelSettings(tool_choice="none", temperature=0.2, max_tokens=120)
    
)

async def main():
    result = await Runner.run(math_agent, "20 * 70 kitne honge?")

    print(result.final_output)

asyncio.run(main())