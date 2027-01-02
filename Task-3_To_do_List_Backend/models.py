from sqlalchemy import Column, Integer, String,Boolean, ForeignKey, DateTime, Date
from sqlalchemy.orm import relationship
from database import Base
from sqlalchemy.sql import func

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True, index=True)
    hashed_password = Column(String, nullable=False)
    # This lets us access a user's tasks through Python objects.
    tasks = relationship("Task", back_populates="owner")


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, unique=False, nullable=False)

    description = Column(String, nullable=True)

    is_completed = Column(
        Boolean,
        default=False,
        nullable=False
    )

    owner_id = Column(
    Integer,
    ForeignKey("users.id"),
    nullable=False,
    index=True
)

    due_date = Column(Date, nullable=True)

    priority = Column(
        String,
        default="medium",
        nullable=False
    )

    category = Column(String, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    owner = relationship("User", back_populates="tasks")
