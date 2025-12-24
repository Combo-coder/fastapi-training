from sqlmodel import SQLModel, create_engine, Session
from ..models.comment import Comment
from ..models.user import User


# create link to db
database_url = "sqlite:///./database.db"
engine = create_engine(database_url)


# dependency to get a session to db
def get_db():
    with Session(engine) as session:
        yield session

# run at start
def create_all_tables():
    print('start create all tables')
    SQLModel.metadata.create_all(engine)