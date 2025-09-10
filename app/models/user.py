from __future__ import annotations

from app.db.base import Base
from app.models.note import Note
from sqlalchemy import Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    hashed_password: Mapped[str] = mapped_column(Text, nullable=False)

    # Forward reference: "Note"
    notes: Mapped[list["Note"]] = relationship( 
        "Note", back_populates="user", cascade="all, delete-orphan"
    )
