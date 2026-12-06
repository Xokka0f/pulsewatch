from datetime import datetime

from sqlalchemy import String, Boolean, DateTime, BigInteger, Integer, ForeignKey, text, Text
from sqlalchemy import UUID as SqlUUID
from uuid import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id",ondelete="CASCADE"))
    token: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    family: Mapped[UUID] = mapped_column(SqlUUID)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    is_revoked: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=text("now()"))

    user:Mapped["User"] = relationship(back_populates="refresh_tokens")