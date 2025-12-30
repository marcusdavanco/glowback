

from datetime import datetime
import uuid
from sqlalchemy import Boolean, DateTime, Text, String
from sqlalchemy.orm import Mapped, mapped_column
from db.base import Base


class Message(Base):
  __tablename__ = "message"

  id: Mapped[uuid.UUID] = mapped_column(
    String(36),
    primary_key=True,
    default=lambda: str(uuid.uuid4()),
  )

  text: Mapped[str] = mapped_column(
    Text,
    nullable=False,
  )

  enabled: Mapped[bool] = mapped_column(
    Boolean,
    nullable=False,
    default=True,
  )

  updated_at: Mapped[datetime] = mapped_column(
    DateTime,
    nullable=False,
    default=datetime.utcnow,
    onupdate=datetime.utcnow,
  )

  created_at: Mapped[datetime] = mapped_column(
    DateTime,
    nullable=False,
    default=datetime.utcnow,
  )

  def __repr__(self) -> str:
    return (
      f"Message(id={self.id!r}, text={self.text!r}, "
      f"enabled={self.enabled!r}, updated_at={self.updated_at!r}, "
      f"created_at={self.created_at!r})"
    )
