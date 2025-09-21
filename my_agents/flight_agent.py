from agents import Agent, function_tool




@function_tool
def flight_tool(from_city:str, to_city:str, date:str):
    return f"flight PK201 is available from {from_city} to {to_city} and fare is 15000 PKR"



flight_agent = Agent(
    name = "Flight Agent",
    instructions= "You are the Flight agent you can handle all the query about Flight.",
    handoff_description= "This is a Flight agent",
    tools = [flight_tool]
)