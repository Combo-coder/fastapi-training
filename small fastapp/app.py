from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import HTTPException
from pydantic import BaseModel, Field

import jwt

SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"

fake_users_db = {
        "username": "johndoe",
        "full_name": "John Doe",
        "email": "johndoe@example.com",
        "password": "2251000",
        "disabled": False,
    }

class Data(BaseModel):
    username: str = Field()
    password : str = Field()


app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer("/login")

app.add_middleware(
    CORSMiddleware, 
    allow_origins = [],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.get("/")
async def home():
    return Data(username="my boy", password="secret key pass")


@app.post("/login/")
async def login(user_data : OAuth2PasswordRequestForm = Depends()):
    if user_data.username == fake_users_db.get("username") and user_data.password == fake_users_db.get("password"):
        
        user_data_set = {"sub" : user_data.username}
        encoded_data = jwt.encode(user_data_set, SECRET_KEY, algorithm=ALGORITHM)
        print(f"your token: {encoded_data}")
        return {
            "access_token" : encoded_data,
            "token_type" : "bearer"
        }
    

@app.get("/admin/")
async def admin(token: str = Depends(oauth2_scheme)):
    print(f"from admin:  {token}")
    if token:
        decoded_data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if decoded_data.get("sub") == fake_users_db.get("username"):
            return {"message" : "welcome admin"}
    raise HTTPException(status_code=401, detail="you are not allowed to visit this page")