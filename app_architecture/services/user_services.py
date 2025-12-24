from sqlmodel import Session
from ..models.user import User


def create_new_user(user_scheme: User, session: Session):
    new_user = User(name=user_scheme.name, email=user_scheme.email)
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

def get_user(id: int):
    pass

    