from fastapi import APIRouter, HTTPException

router = APIRouter()


users = [
    {
        "name": "bobson",
        "age" : 15
    }, 
    {
        "name": "christ",
        "age" : 14
    },
    {
        "name": "miky",
        "age" : 20
    },
    {
        "name": "el-G",
        "age" : 19
    }
]

@router.get("/users", tags=["users"])
async def get_all_users():
    return users

@router.get("/user/{id}", tags=["users"])
async def get_user(id: int):
    if id <= len(users) - 1:
        return users[id]
    raise HTTPException(status_code=404, detail="user not found")
