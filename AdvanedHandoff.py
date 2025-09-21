# from agents import Agent, Runner, ModelSettings,function_tool, handoff
# from my_config import config
# import asyncio



# billing_agent = Agent(
#     name="billingAgent",
#     instructions="you aret he billing agent you can solve queries just related to billing.",

# )

# refund_agent = Agent(
#     name="refundAgent",
#     instructions="you are the refund agent you can solve queries just related to refund.",
# )

# # ab yaha per m refund agent k bht saray custom agent bana rha hun kyun k refund se related bht si query ho sakhti hain like product broken, not related porduct as my order, bad product

# # handoff means ye like ek agent hy jo k refund se related kam karega ye mne refund agent ka ek child bana diya ab ishi tarha m jitne chahun child bana sakta hun broken ka alag, bad product ka alag 
# custom_refund_handoff = handoff(
#     agent=refund_agent,
#     tool_name_override="custom_refund_tool",
#     tool_description_override="handles user refund request with extra care."
# )

# damage_refund_handoff = handoff(
#     agent=refund_agent,
#     tool_name_override="damage_refund_tool",
#     tool_description_override="handle refund due to damage item."
# )

# late_delivery_refund_handoff = handoff(
#     agent=refund_agent,
#     tool_name_override="late_delivery_refund_tool",
#     tool_description_override="handle refund due to late delivery"
# )


# triage_agent = Agent(
#     name="TriageAgent",
#     instructions="you can analyze the user query then handoff the query according to user questions.",
#     handoffs=[custom_refund_handoff, damage_refund_handoff, late_delivery_refund_handoff, billing_agent],
# )

# # I need a refund for my recent product prompt
# async def main():
#     res = await Runner.run(triage_agent, "My product arrived 10 days late. I want a refund",run_config=config)
#     print(res.final_output)

 
# if __name__ == "__main__":
#     asyncio.run(main())







# ====================== most advaned handsoff =========================================
from agents import function_tool, Agent, HandoffInputData,RunContextWrapper, handoff, TResponseInputItem, Runner, ToolCallItem, ToolCallOutputItem, MessageOutputItem, HandoffCallItem, HandoffOutputItem
from typing import Any
from agents.extensions import handoff_filters
from my_config import config
import asyncio
# ========================= weather agent & tool ===============================

@function_tool
def weather_tool(city:str)->str:
    return f"the weather of {city} is rainy"


weather_agent = Agent(
    name="weatherAgent",
    instructions="You are the weather agent you can handle all the query about weather.",
    handoff_description="This is a weather agent",
    tools=[weather_tool]
)

# ============================ hotel agent & tool ====================================

@function_tool
def hotel_agent(city:str)->str:
    "search hotel in city"
    return """
    - PC hotel, 1 night fare 28000, single bed, free wifi, free parking
    - MovenPick, 1 night fare 20000, single bed, free wifi, free parking
"""


hotel_agent = Agent(
    name="hotelAgent",
    instructions="You are the Hotel agent you can handle all the query about Hotel.",
    handoff_description="This is a Hotel agent",
    tools=[hotel_agent]
)


# ============================ flight agent & tool ====================================

@function_tool
def flight_tool(from_city:str, to_city:str, date:str):
    return f"flight PK201 is available from {from_city} to {to_city} and fare is 15000 PKR"


flight_agent = Agent(
    name="flightAgent",
    instructions="You are the Flight agent you can handle all the query about Flight.",
    handoff_description="This is a Flight agent",
    tools=[flight_tool]
)


# ============================ AGENT HANDSOFF FILTER ====================================
# yaha per agent handoff filter karega

def filter_handoff(input_data: HandoffInputData)-> HandoffInputData:
    input_data = handoff_filters.remove_all_tools(input_data)
    history = input_data.input_history[-2:]
    return HandoffInputData(
        input_history=history,
        pre_handoff_items= input_data.pre_handoff_items,
        new_items=input_data.new_items
    )


def enabled_handoff(ctx: RunContextWrapper[Any], agent: Agent)-> bool:
    return True


triage_agent = Agent(
    name="triageAgent",
    instructions="""
     You are a triage agent, you can handoff to weather,flight or hotel agent
     if user asking for. You can answer your self if not handoff to agents
""",
handoffs=[handoff(weather_agent, input_filter=filter_handoff, is_enabled=enabled_handoff),
          hotel_agent,
          flight_agent
          ]
)


# yaha per traige agent ki query baki agents k pas jayegi or baki agents ki query return triage agent k pas ayegi
weather_agent.handoffs.append(triage_agent)
flight_agent.handoffs.append(triage_agent)
hotel_agent.handoffs.append(triage_agent)


async def main():
    starting_agent = triage_agent
    data_input: list[TResponseInputItem] = []
    while True:
        msg = input("Enter the query: ")
        print("\n\n")
        data_input.append({"role": "user", "content": msg})

        if msg == "exit":
            break

        result = await Runner.run(
            starting_agent,
            input=data_input,
            run_config=config
        )
        # print(result.final_output
        for item in result.new_items:
            if isinstance(item, ToolCallItem):
                print(f"tool call : {item.raw_item.name}")
            elif isinstance(item, ToolCallOutputItem):
                print(f"tool output : {item.output}")
            elif isinstance(item, MessageOutputItem):
                print(
                    f"final output from agent : {item.agent.name} is : {item.raw_item.content[0].text}"
                )
            elif isinstance(item, HandoffCallItem):
                print(f"hand off start for : {item.raw_item.name}")
            elif isinstance(item, HandoffOutputItem):
                print(
                    f"handoff complete from {item.source_agent.name} to {item.target_agent.name}"
                )
            else:
                print("nothing")
            print("================================================")
        starting_agent = triage_agent
        data_input = result.to_input_list()
        result.last_response_id


asyncio.run(main())

