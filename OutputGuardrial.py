from agents import Agent, Runner,output_guardrail,RunContextWrapper,TResponseInputItem, GuardrailFunctionOutput, OutputGuardrailTripwireTriggered
import asyncio
from my_config import config
from pydantic import BaseModel
from typing import Any



class MathOutput(BaseModel):
    is_math: bool
    reason: str

@output_guardrail
async def check_output(ctx:RunContextWrapper[Any], agent:Agent[Any], output_data:str | list[TResponseInputItem])->GuardrailFunctionOutput:
    print("Output Data: ", output_data)

    output_agent = Agent(
        name="output agent",
        instructions="Check and verify if output is related to math",
        output_type=MathOutput
    )
    res = await Runner.run(output_agent,output_data,context=ctx.context, run_config=config)
    final_output = res.final_output
    print(final_output)

    return GuardrailFunctionOutput(
        output_info=final_output, tripwire_triggered=not final_output.is_math
    )


math_agent = Agent(
        name= "Math Agent",
        instructions="You are a math agent. Always answer with a math solution.",
        output_guardrails=[check_output]
    )


async def main():
    try:
        msg = input("Enter your questoin: ")
        result = await Runner.run(math_agent, msg, run_config=config)
        print(f"\n\n final output : {result.final_output}")
    except OutputGuardrailTripwireTriggered as ex:
        print("Error : Output not allowed by guardrail", ex)


asyncio.run(main())