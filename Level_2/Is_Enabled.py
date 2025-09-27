from pydantic import BaseModel
from agents import output_guardrail, Runner, Agent, function_tool, RunContextWrapper
from my_config import config
import asyncio


class Admin(BaseModel):
    name: str
    user_role: str

# Creating an instance of an Object
admin = Admin(name="James", user_role="Admin")

# dynamic function
def is_Admin(context: RunContextWrapper[Admin], agent):
    user_role = context.context.user_role
    user_name = context.context.name
   
    if user_role == "SuperAdmin":
        return True
   
    elif user_role == "Admin" and user_name in ["James", "Sarah", "Michael"] :
        return True

@function_tool(is_enabled=is_Admin)
def add_members_to_whatsapp_group(member_name: str, group_name: str):
    return f'{member_name} has been added to {group_name} group'

async def main():
    agent = Agent(
        name="assistant",
        instructions="You are a helpful assistant. Help the user with its queries.",
        tools=[add_members_to_whatsapp_group]
    )

    result = await Runner.run(
        agent,
        "Add Ali Jawwad to WhatsApp group named Friends",
        run_config=config,
        context=admin
    )
    print(result.final_output)



if __name__ == "__main__":
    asyncio.run(main())





#     Will the function tool be enabled for the LLM?
# *
 
# Dropdown
# 0/5
# 1. Yes: Becasue Super Admins should always have the access
# 2. Yes: Because user_role is Admin and the name is James
# 3. No: Because user_role is not Admin niether name is James, Sarah or Micheal
 
# Correct answer
# Yes: Because user_role is Admin and the name is James