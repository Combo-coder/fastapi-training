from fastapi import APIRouter, Depends
from typing import Annotated
from sqlmodel import Session
from ..services import comment_services
from ..models.comment import Comment
from ..db.session import get_db

comment_router = APIRouter(prefix='/comment', tags=["comments"])

@comment_router.get("/{id}")
async def get_comment(id: int):
    comment = comment_services.get_comment(id)
    return {'comment' : comment}


@comment_router.post('/')
async def post_comment(comment: Comment, session: Annotated[Session, Depends(get_db)]):
    new_coment = comment_services.create_comment(comment, session)
    return {"created comment" : new_coment}
    


@comment_router.get("/")
async def get_all_comments():
    results = comment_services.all_comments()
    return results


@comment_router.delete("/{id}")
async def del_comment(id: int):
    result = comment_services.delete_comment(id)
    return {'result' : result}