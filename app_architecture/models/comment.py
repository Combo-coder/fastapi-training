from sqlmodel import SQLModel, Field
from typing import Annotated


class Comment(SQLModel, table=True):
    id : Annotated[int, Field(default=None, primary_key=True)]
    title: Annotated[str, Field()]
    description: Annotated[str, Field()]