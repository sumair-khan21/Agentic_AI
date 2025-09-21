# from dotenv import load_dotenv, find_dotenv
# import os
# from agents import AsyncOpenAI, OpenAIChatCompletionsModel,Agent, Runner, ModelSettings, ItemHelpers
# import asyncio
# from openai.types.responses import ResponseTextDeltaEvent



# load_dotenv(find_dotenv(), override=True)
# api_key = os.getenv('GEMINI_API_KEY')
# base_url = os.getenv('BASE_URL')
# model_name = os.getenv('GEMINI_MODEL_NAME')

# client = AsyncOpenAI(api_key=api_key, base_url=base_url)
# model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)



# async def main():
#     simple_agent = Agent(
#     name="Helper Agent",
#     instructions="you are a helpful assistant that helps users with their queries.",
#     model=model,
#     model_settings=ModelSettings(temperature=0.8, max_tokens=500)
# )
    # result = Runner.run_streamed(
    #     simple_agent,
    #     input="Tell me 10 jokes about computers.",
    # )

    # async for event in result.stream_events():
    #     if event.type == "raw_response_event" and isinstance(event.data,ResponseTextDeltaEvent):
    #         print("=====>", event.data.delta)

    # print("Last agent", result.last_agent)
    # print("Final output", result.final_output)

#     # print("======= Streaming Start ========")

#     # async for event in result.stream_events():
#     #     if event.type == "raw_response_event":
#     #         continue
#     #     elif event.type == "agent_updated_stream_event":
#     #         print(f"Agent Update: {event.new_agent.name}, Instructions: {event.new_agent.instructions}")
#     #         continue
#     #     elif event.type == "run_item_stream_event":
#     #         if event.item.type == "tool_call_item":
#     #             print("-- Tool was called")
#     #         elif event.item.type == "tool_call_output_item":
#     #             print(f"-- Tool output: {event.item.output}")
#     #         elif event.item.type == "message_output_item":
#     #             print(f"-- Message: {ItemHelpers.text_message_output(event.item)}")
#     #         else:
#     #             pass

#     # print("======= Streaming End ========")


# if __name__ == "__main__":
#     asyncio.run(main())







# save as run_streamed_fixed.py
from dotenv import load_dotenv, find_dotenv
import os
import asyncio

from agents import AsyncOpenAI, OpenAIChatCompletionsModel, Agent, Runner, ModelSettings, function_tool
from openai.types.responses import ResponseTextDeltaEvent

load_dotenv(find_dotenv(), override=True)
api_key = os.getenv('GEMINI_API_KEY')
base_url = os.getenv('BASE_URL')
model_name = os.getenv('GEMINI_MODEL_NAME')

client = AsyncOpenAI(api_key=api_key, base_url=base_url)
model = OpenAIChatCompletionsModel(openai_client=client, model=model_name)


@function_tool
def get_weather(city: str) -> str:
    return f"the current weather of {city} is cloudy"


async def main():
    simple_agent = Agent(
        name="Helper Agent",
        instructions="you are a helpful assistant that helps users with their queries.",
        model=model,
        model_settings=ModelSettings(temperature=0.8, max_tokens=500)
    )

    # IMPORTANT: await the streaming call
    result =  Runner.run_streamed(
        starting_agent=simple_agent,
        input="Tell me 10 jokes about computers."
    )

    # Iterate async over events
    async for event in result.stream_events():
        # Debug print of raw event type (helpful during dev)
        print("STREAM EVENT TYPE:", getattr(event, "type", None))

        # event.data can be many different typed objects — check safely
        data = getattr(event, "data", None)

        # 1) If this is a ResponseTextDeltaEvent, print delta chunk
        if isinstance(data, ResponseTextDeltaEvent):
            # delta is the partial text (string). Print without newline to stream smoothly.
            print(data.delta, end="", flush=True)

        # 2) Else: you might want to handle other event types (tool calls, tool results, etc.)
        else:
            # For debugging, show small summary of the data object
            if data is not None:
                print("\n[other event data]", type(data), getattr(data, "type", None))

    # After streaming completes
    print("\n--- STREAMING COMPLETE ---")
    print("Last agent:", result.last_agent)
    print("Final output:", result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
