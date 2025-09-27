
# yaha srif structure banega or validtion nhi hogi dosra ye hame constructure bhi banana padga
# class User:
#     def __init__(self, name:str, id: int):
#         self.name = name
#         self.id = id


# u = User(name=10, id="Sumair")
# print(u.name)



# from pydantic import BaseModel

# yaha dono kam honge
# class User(BaseModel):
#     name: str
#     id: int

# u = User(name="sumair", id=10)

# print(u.name)



# yaha validation nhi hogi just structure m milega or hame init k constructure nhi banega
from dataclasses import dataclass
# ye dono kam kareaga
from pydantic.dataclasses import dataclass

@dataclass
class User:
    name:str
    id: int

u = User(name=10, id="Sumair")
print(u)
