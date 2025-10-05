from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime, timedelta


def create_ticket(db: Session, ticket: schemas.TicketCreate, owner_id: int):
    sla = datetime.utcnow() + timedelta(hours=24)
    db_ticket = models.Ticket(**ticket.dict(), owner_id=owner_id, sla_deadline=sla)
    db.add(db_ticket)
    db.commit()
    db.refresh(db_ticket)
    return db_ticket


def get_tickets(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Ticket).offset(skip).limit(limit).all()


def get_ticket(db: Session, ticket_id: int):
    return db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()


def update_ticket(db: Session, ticket_id: int, data: dict):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    for key, value in data.items():
        setattr(ticket, key, value)
    db.commit()
    db.refresh(ticket)
    return ticket


def add_comment(db: Session, ticket_id: int, author_id: int, content: str, parent_id: int = None):
    db_comment = models.Comment(content=content, ticket_id=ticket_id, author_id=author_id, parent_id=parent_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment