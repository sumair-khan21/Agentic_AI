from agents import Agent, function_tool


@function_tool
def hotel_agent(city:str)->str:
    "search hotel in city"
    return """
    - PC hotel, 1 night fare 28000, single bed, free wifi, free parking
    - MovenPick, 1 night fare 20000, single bed, free wifi, free parking
"""




hotel_agent = Agent(
    name = "Hotel Agent",
    instructions= "You are the Hotel agent you can handle all the query about Hotel.",
    handoff_description= "This is a Hotel agent",
    tools = [hotel_agent]
)