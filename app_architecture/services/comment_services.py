from sqlmodel import Session
from ..models.comment import Comment


def create_comment(comment: Comment, session: Session):
    new_comment = Comment(title=comment.title, description=comment.description)
    session.add(new_comment)
    session.commit()
    session.refresh(new_comment)
    return new_comment


def get_comment(id: int):
    pass
    
def all_comments():
    return

def delete_comment(id):
   pass