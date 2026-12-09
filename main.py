from fastapi import FastAPI
from pydantic import BaseModel

# Launch server: uvicorn main:app --reload
app = FastAPI()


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


@app.get("/")
async def root():
    return {"msg": "Hello world!"}


@app.get("/users")
async def get_users():
    return users


@app.get("/user/{user_id}")
# ! Not async
def get_user_by_id(user_id: int):
    # Path parameter
    user = list(filter(lambda user: user.user_id == user_id, users))
    return user[0] if user else {"msg": "User not found"}


@app.post("/submit")
async def submit(user: User):
    if type(get_user_by_id(user.user_id)) == User:
        return {"msg": "User has already exists"}
    users.append(user)
    return {"msg": "User added successfully"}


@app.put("/update")
async def update(user: User):
    for user_index in range(len(users)):
        if users[user_index].user_id == user.user_id:
            users[user_index] = user
            return {"msg": "User edited"}
    return {"msg": "User doesn't exist"}


@app.delete("/delete")
async def delete(user_id: int):
    # Query param
    if type(get_user_by_id(user_id)) != User:
        return {"msg": "User doesn't exist"}
    users.remove(get_user_by_id(user_id))
    return {"msg": "Deleted user"}
