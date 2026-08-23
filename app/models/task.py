from app.database.database import Base
from sqlalchemy import func, Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)
    priority = Column(String(20), nullable=False)
    status = Column(String(20), default="pending")

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="tasks"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    category_id = Column(
    Integer,
    ForeignKey("categories.id"),
    nullable=True
)

    category = relationship(
        "Category",
        back_populates="tasks"
    )