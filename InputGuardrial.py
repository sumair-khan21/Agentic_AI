from agents import Agent, Runner, ModelSettings, input_guardrail, RunContextWrapper, TResponseInputItem, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
import asyncio
from my_config import config
from pydantic import BaseModel
from typing import Any



class MathOutput(BaseModel):
    is_math: bool
    reason: str

@input_guardrail
# ctx ki type hy RunContextWrapper or agent ki type iski Agent hy input_data iski type TResponseInputItem ye list of dict ki form m data milta hy background m
async def checkInput(ctx:RunContextWrapper[Any], agent:Agent[Any], input_data: str | list[TResponseInputItem])-> GuardrailFunctionOutput:
    print("input Data =======>", input_data)

    input_agent = Agent(
        name="InputGuardrilAgent",
        instructions="Check and verify if input is related to math",
        output_type=MathOutput,
    )
    res = await Runner.run(input_agent, input_data, context=ctx.context, run_config=config)
    final_output = res.final_output
    print(final_output)

    # GuardrailFunctionOutput ye check karega k input ka data sahi hay ya nhi not isliye use kiya hy k agr tripwire_triggered true hota hy toh sara kam freeze ho jata hame isko ulta krna padega ta k condition sahi match ho
    return GuardrailFunctionOutput(
        output_info=final_output, tripwire_triggered=not final_output.is_math
    )


math_agent = Agent(
    name="mathAgent",
    instructions="You are the math agent",
    input_guardrails=[checkInput],
)
    

general_agent = Agent(
    name="generalAgent",
    instructions="You are the Helpful agent",
)


async def main():
    try:
        msg = input("Enter any Question: ")
        res = await Runner.run(math_agent, msg,run_config=config)
        print(f"\n\n final output : {res.final_output}")
    except InputGuardrailTripwireTriggered as ex:
        print("Error : invalid prompt", ex)
        # agr koi error aye toh InputGuardrailTripwireTriggered ye class run hogi code distroy nhi hoga


asyncio.run(main())