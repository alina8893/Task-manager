from sqlalchemy import Column, Integer, String, ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base

class Task(Base):

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)

    title = Column(String, nullable=False)

    description = Column(String)

    status = Column(String, default="pending")

    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship(
        "User", back_populates="tasks")
