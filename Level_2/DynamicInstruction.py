from pydantic import BaseModel
from agents import Runner, Agent, RunContextWrapper
from my_config import config
import asyncio
from typing import Optional


# class CartItems(BaseModel):
#     product: str
#     user_id: Optional[int] = None
#     brand: Optional[str] = None
#     total_amount: int

# cart = CartItems(product="Mobile", total_amount=342398)

# async def main():
#     agent = Agent[CartItems](  
#         name="Assistant",
#         instructions="""Call the tool for any information regarding products."""
#     )

#     result = await Runner.run(
#         starting_agent=agent,
#         input="What is the total amount of the products?",
#         context=cart,
#         run_config=config
#     )
#     print("Final Answer",result.final_output)

# if __name__ == "__main__":
#     asyncio.run(main())





# # What would be LLM response for the given user input?
# # *
 
# # Dropdown
# # 0/5
# # 1. The total amount of the products is 342398
 
# # 2. I do not have any information about total amount of the product.
# # 3. The LLM will return the entire cart dictionary in JSON format
# # Correct answer
# # I do not have any information about total amount of the product.






# =======================================================================================================



# class UserContext(BaseModel):
#     id: int
#     name: str

# user = UserContext(name='Ali', id=123)

# def dynamic_instructions(
#     context: RunContextWrapper[UserContext], agent: Agent[UserContext]
# ) -> str:
#     return f"The user's name is {context.context.name}. Help them with their questions."

# agent = Agent[UserContext](
#     name="Triage agent",
#     instructions=dynamic_instructions,
# )

# result = Runner.run_sync(
#     starting_agent=agent,
#     input="What is the name of the user?",
#     context=user,
#     run_config=config
# )

# print(result.final_output)



# What will be the response of the LLM when asked about user's name?
# 1. The LLM will return the entire user instance as it's response
# 2. The LLM will return "The user name is Ali"
# 3. LLM wont have any information about the user


# =======================================================================================================



class Developer(BaseModel):
   name: str
   developer_type: str

developerOne = Developer(
   name="Sarah",
   developer_type="frontend"
)

async def my_dynamic_instructions(ctx: RunContextWrapper[Developer], agent: Agent):
   if ctx.context.developer_type == 'frontend':
       return """
           Recommend YouTube channels focused on frontend development
       """
   elif ctx.context.developer_type == "backend":
       return """
           Recommend YouTube channels focused on backend development
       """

tech_agent = Agent(
   name="Tech Recommender Agent",
   instructions=my_dynamic_instructions,
)

async def main():
    result = await Runner.run(
        tech_agent,
        'Can you recommend some good YouTube channels for learning?',
        run_config=config,
        context=developerOne
    )
    print(result.final_output)
    print("Last agent ============> ", result.last_agent)

if __name__ == "__main__":
    asyncio.run(main())









# What instructions will be received by the agent?

# *
 
# Dropdown
# 5/5
# 1. Recommend YouTube channels focused on frontend development
 
# 2. Recommend YouTube channels focused on backend development
# 3. Recommend Youtube channels related to cloud development