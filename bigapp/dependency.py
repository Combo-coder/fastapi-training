from typing import Annotated

from fastapi import HTTPException, Header

async def get_token_header(token: Annotated[str, Header()]):
    if token != "super_token":
        raise HTTPException(status_code=401, detail="wrong token")
    
async def get_token_body(token:str):
    if token != "my_other_secret_token":
        raise HTTPException(status_code=400, detail="no other token found!!!")