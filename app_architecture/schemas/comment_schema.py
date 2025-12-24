from pydantic import BaseModel


class CommentSchema(BaseModel):
    title: str
    description: str