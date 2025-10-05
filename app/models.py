from datetime import datetime
from app.database import Base

from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime, Enum, Text
from sqlalchemy.orm import relationship
import enum

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True)          # <- length added
    hashed_password = Column(String(255))                         # <- length added
    role = Column(String(50), default="user")                     # <- length added
    created_at = Column(DateTime, default=datetime.utcnow)

class TicketStatus(enum.Enum):
    OPEN = "OPEN"
    ASSIGNED = "ASSIGNED"
    IN_PROGRESS = "IN_PROGRESS"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"

class PriorityEnum(enum.Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

# class Ticket(Base):
#     __tablename__ = "tickets"
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String(255))                                   # <- length added
#     description = Column(String(1000))                             # <- adjust as needed
#     status = Column(String(50), default="open")                   # <- length added
#     created_by = Column(Integer, ForeignKey("users.id"))
#     created_at = Column(DateTime, default=datetime.utcnow)
#     comments = relationship("Comment", back_populates="ticket")

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    status = Column(Enum(TicketStatus), default=TicketStatus.OPEN)
    priority = Column(Enum(PriorityEnum), default=PriorityEnum.LOW)
    created_by_id = Column(Integer, ForeignKey("users.id"))
    assigned_to_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    sla_deadline = Column(DateTime, nullable=True)
    breached = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    # Relationship to comments
    comments = relationship("Comment", back_populates="ticket", cascade="all, delete-orphan")
    created_by = relationship("User", foreign_keys=[created_by_id])
    assigned_to = relationship("User", foreign_keys=[assigned_to_id])

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Foreign key linking to Ticket
    ticket_id = Column(Integer, ForeignKey("tickets.id"), nullable=False)
    # Foreign key linking to User (optional, if you have a User model)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relationships
    ticket = relationship("Ticket", back_populates="comments")  # link to Ticket
    # Optional: user = relationship("User", back_populates="comments")  
