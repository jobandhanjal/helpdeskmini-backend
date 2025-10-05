from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.routers.auth import get_current_user  # We'll define this helper in auth.py

router = APIRouter()

# --------------------------
# Get all tickets
# --------------------------
@router.get("/", response_model=list[schemas.TicketOut])
def get_tickets(db: Session = Depends(get_db)):
    return db.query(models.Ticket).all()

# --------------------------
# Get a single ticket by ID
# --------------------------
@router.get("/{ticket_id}", response_model=schemas.TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket

# --------------------------
# Create a new ticket
# --------------------------
@router.post("/", response_model=schemas.TicketOut)
def create_ticket(ticket: schemas.TicketCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_ticket = models.Ticket(
        title=ticket.title,
        description=ticket.description,
        created_by=current_user.id
    )
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket

# --------------------------
# Update ticket status (optional)
# --------------------------
@router.patch("/{ticket_id}", response_model=schemas.TicketOut)
def update_ticket_status(ticket_id: int, status: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    ticket.status = status
    db.commit()
    db.refresh(ticket)
    return ticket

# --------------------------
# Delete a ticket (optional)
# --------------------------
@router.delete("/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    db.delete(ticket)
    db.commit()
    return {"detail": "Ticket deleted successfully"}
