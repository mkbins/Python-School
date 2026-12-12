from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel

app = FastAPI()
oauth2 = OAuth2PasswordBearer(tokenUrl="/login")


class User(BaseModel):
    username: str
    email: str
    age: int
    enabled: bool


class UserAuth(User):
    pin: int
    root: bool


users = [
    UserAuth(
        username="Mike",
        email="mike@corp.com",
        age=25,
        enabled=True,
        pin=235167,
        root=True,
    ),
    UserAuth(
        username="Tom",
        email="tom@corp.com",
        age=31,
        enabled=True,
        pin=972150,
        root=False,
    ),
    UserAuth(
        username="Susan",
        email="susan@corp.com",
        age=40,
        enabled=False,
        pin=205816,
        root=True,
    ),
]


def search_auth_by_username(username: str) -> UserAuth:
    username = list(filter(lambda u: u.username == username, users))
    if len(username) == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return username[0]


def search_user_by_username(username: str) -> User:
    username = list(filter(lambda u: u.username == username, users))
    if len(username) == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return User(
        **username[0].model_dump(include={"username", "email", "age", "enabled"})
    )


# Dependency
async def current_user(token: str = Depends(oauth2)) -> User:
    return User(**search_user_by_username(token).model_dump())


@app.post("/login")
async def login(form: OAuth2PasswordRequestForm = Depends()):
    auth_user = search_auth_by_username(form.username)
    try:
        form.password = int(form.password)  # convert password to int
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="Pin must be an integer"
        )
    if form.password != auth_user.pin:  #  form.password is a string, must be a int
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Bad password"
        )
    return {"access_token": auth_user.username, "token_type": "bearer"}


@app.get("/users/me")
async def whoami(user: User = Depends(current_user)):
    return user
