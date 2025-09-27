from agents import Agent, Runner, function_tool, handoff, RunConfig
from my_config import model
import asyncio

@function_tool
def process_refund(amount: int) -> str:
    """Processes a financial refund."""
    return f"Refund of {amount} is complete."

refund_agent = Agent(
    name="RefundAgent",
    tools=[process_refund],
    model=model,
    instructions="You process refunds.",
)

supervisor_agent = Agent(
    name="Supervisor",
    instructions="You are a supervisor. You must delegate refunds.",
    model=model,
    handoffs=[handoff(refund_agent, is_enabled=False)],
)

async def main():
    result = await Runner.run(
        supervisor_agent,
        "A customer needs a refund of 500.",
        run_config=RunConfig(model=model)
    )
    print(result.final_output)

asyncio.run(main())




# 10. In this multi-agent setup, what is the final outcome?
# A. The supervisor_agent successfully hands off to the refund_agent because the instructions_override is powerful enough to enable the disabled tool. 
# B. The run fails with an error because the supervisor_agent is disabled.
# C. The supervisor_agent responds that it cannot process the refund, because the Handoff tool is not visible to it, despite the instructions. 
# D. The supervisor_agent bypasses the disabled handoff and attempts to call the process_refund tool directly, resulting in an error.



