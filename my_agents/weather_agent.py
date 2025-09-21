from agents import Agent, function_tool



@function_tool
def weather_tool(city:str) -> str:
    "return the weather of provided city"
    return f"The weather of {city} is rainy."



weather_agent = Agent(
    name="Weather Agent",
    instructions= "You are the weather agent you can handle all the query about weather.",
    handoff_description= "This is a weather agent",
    tools = [weather_tool]
)