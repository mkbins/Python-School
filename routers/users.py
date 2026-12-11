from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

# Launch server: uvicorn main:app --reload
router = APIRouter()


# User model
class User(BaseModel):
    user_id: int
    name: str
    surname: str
    age: int


# User list (fake database)
users: list = [
    User(user_id=1, name="John", surname="Doe", age=30),
    User(user_id=2, name="Ana", surname="Jones", age=24),
    User(user_id=3, name="Mike", surname="Smith", age=17),
]


@router.get("/")
async def root():
    return {"msg": "Hello world!"}


@router.get("/users")
async def get_users():
    return users


@router.get("/user/{user_id}", status_code=202)
# ! Not async
def get_user_by_id(user_id: int):
    # Path parameter
    user = list(filter(lambda user: user.user_id == user_id, users))
    return user[0] if user else {"msg": "User not found"}


@router.post("/submit", status_code=201)
async def submit(user: User):
    if type(get_user_by_id(user.user_id)) == User:
        raise HTTPException(status_code=400, detail="User has already exists")
    users.append(user)
    return {"msg": "User added successfully"}


@router.put("/update", status_code=202)
async def update(user: User):
    for user_index in range(len(users)):
        if users[user_index].user_id == user.user_id:
            users[user_index] = user
            return {"msg": "User edited"}
    raise HTTPException(status_code=404, detail="User not found")


@router.delete("/delete")
async def delete(user_id: int):
    # Query param
    if type(get_user_by_id(user_id)) != User:
        raise HTTPException(status_code=404, detail="User not found")
    users.remove(get_user_by_id(user_id))
    return {"msg": "Deleted user"}
