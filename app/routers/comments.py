from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.routers.auth import get_current_user  # JWT helper

router = APIRouter()

# --------------------------
# Get all comments for a ticket
# --------------------------
@router.get("/{ticket_id}", response_model=list[schemas.CommentOut])
def get_comments(ticket_id: int, db: Session = Depends(get_db)):
    comments = db.query(models.Comment).filter(models.Comment.ticket_id == ticket_id).all()
    return comments

# --------------------------
# Add comment to a ticket
# --------------------------
@router.post("/{ticket_id}", response_model=schemas.CommentOut)
def add_comment(ticket_id: int, comment: schemas.CommentCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")

    db_comment = models.Comment(
        ticket_id=ticket_id,
        user_id=current_user.id,
        text=comment.text
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

# --------------------------
# Delete comment (optional)
# --------------------------
@router.delete("/{comment_id}")
def delete_comment(comment_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    comment = db.query(models.Comment).filter(models.Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    if comment.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this comment")
    db.delete(comment)
    db.commit()
    return {"detail": "Comment deleted successfully"}
