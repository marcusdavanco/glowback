from datetime import datetime
import uuid
from sqlalchemy import Boolean, DateTime, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
  __abstract__ = True

  id: Mapped[str] = mapped_column(
    String(36),
    primary_key=True,
    default=lambda: str(uuid.uuid4()),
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
