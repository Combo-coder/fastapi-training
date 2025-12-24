from fastapi import Depends, FastAPI, Body, Path
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from typing import Annotated
import jwt
from jwt import PyJWTError
import secrets
from passlib.hash import bcrypt

app = FastAPI()

origins = []


app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)


class User(BaseModel):
    username : str
    password : str

class Count:
    def __init__(self, count: int):
        self.count : int = count


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")
users_db : dict[int, User] = {}
counter = Count(0)
SECRET_KEY = secrets.token_hex(32)
ALGORITHM = "HS256"



@app.get("/")
async def home():
    return {"message" : "welcome home"}


@app.post("/register/")
async def create_user(user: Annotated[User, Body()]):
    counter.count += 1
    new_user = User(username=user.username, password=bcrypt.hash(user.password))
    users_db.update({counter.count : new_user})
    print(users_db)
    return {"message" : "user created successfully"}


@app.get("/user/{id}")
async def get_user(id: Annotated[int, Path(gt=0)]):
    if id <= counter.count:
        current_user = users_db[id]
        return {"current user" : current_user.username}
    return {"error" : "user not found"}


@app.post("/login")
async def login(data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    for selected_user in users_db.values():
        if selected_user.username == data.username:
            if bcrypt.verify(data.password, selected_user.password):
                data_to_encode_in_token = {"sub": data.username}
                access_token = jwt.encode(data_to_encode_in_token, SECRET_KEY, algorithm=ALGORITHM)
                print(access_token)
                return {"access_token": access_token, "token_type" : "bearer"}
            else:
                return {"error": "wrong password"}
    return {"error" : "you should register first, go to /register/"}


@app.get("/me/")
async def current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    try:    
        data_to_decode = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        current_user_name = data_to_decode.get("sub")
        for selected_user in users_db.values():
            if selected_user.username == current_user_name:
                return {"message": f"welcome to YOUR homepage {current_user_name}"}
    except PyJWTError:
        return {"error" : "wrong token, go to /login/"}
