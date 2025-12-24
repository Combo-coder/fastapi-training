from fastapi import APIRouter, Depends
from typing import Annotated
from sqlmodel import Session
from ..services import user_services
from ..models.user import User
from ..db.session import get_db


user_router = APIRouter(prefix="/user", tags=["users"])


@user_router.post("/")
async def create_user(user: User, session: Annotated[Session, Depends(get_db)]):
    db_user = user_services.create_new_user(user, session)
    return {"created_user": db_user}


@user_router.get("/{id}")
async def get_user(id: int):
    user = user_services.get_user(id)
    return {'user' : user}