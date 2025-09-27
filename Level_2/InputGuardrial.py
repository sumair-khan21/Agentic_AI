from pydantic import BaseModel
from agents import input_guardrail, Runner, Agent, GuardrailFunctionOutput
from my_config import config
import asyncio




class MedicineOutput(BaseModel):
    response: str
    isMedicineQuery: bool

guardrail_agent = Agent(
    name = 'Guardrail agent',
    instructions=""" You are a guardrail agent. Your task to keep an eye on user query. User query should only be related to medicine """,
    output_type= MedicineOutput
)

@input_guardrail
async def medicine_guardrail(ctx, agent, input) -> GuardrailFunctionOutput:
    result = await Runner.run(guardrail_agent, input, run_config=config)
    return GuardrailFunctionOutput(
        output_info = result.final_output,
        tripwire_triggered = not result.final_output
    )

medicine_agent = Agent(
    name = "Medicine Agent",
    instructions = """ You are a medicine agent your task is to is to answer queries related to medicine. """
)

triage_agent = Agent(
    name = "Tirage Agent",
    instructions = """ You are a triage agent your task is to delegate the task to appropriate agent. """,
    handoffs=[medicine_agent],
    input_guardrails=[medicine_guardrail]
)

async def main():
    res = await Runner.run(triage_agent, "who is the first PM of USA?", run_config=config)
    print(res.final_output)


if __name__ == "__main__":
    asyncio.run(main())








# Is Input Guardrail attached to the agent where it should be?
# *
 
# Dropdown
# 0/5
# 1. No, Input Guardrails should be on the medicine agent as the query is related to Medicine
 
# 2. Yes, Input Guardrails are correctly placed as they run on the First Agent
# 3. Input Guardails can be placed anywhere
# Correct answer
# Yes, Input Guardrails are correctly placed as they run on the First Agent



