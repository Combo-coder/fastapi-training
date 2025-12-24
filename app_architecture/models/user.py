from sqlmodel import SQLModel, Field
from typing import Annotated


class User(SQLModel, table=True):
    id: Annotated[int, Field(default=None, primary_key=True)]
    name: Annotated[str, Field(index=True)]
    email:Annotated[str, Field(index=True, unique=True)]