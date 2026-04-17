"""
Kundali ORM model — stores generated horoscope data.
"""

import uuid
from datetime import datetime, date, time, timezone
from sqlalchemy import String, Date, Time, Float, DateTime, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class Kundali(Base):
    """A generated Vedic Kundali (horoscope) record."""

    __tablename__ = "kundalis"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # ── Birth details ─────────────────────────────────────────
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    date_of_birth: Mapped[date] = mapped_column(Date, nullable=False)
    time_of_birth: Mapped[time] = mapped_column(Time, nullable=False)
    place_of_birth: Mapped[str] = mapped_column(String(300), nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    timezone_str: Mapped[str] = mapped_column(String(50), nullable=False)

    # ── Computed astrology data (stored as JSON) ──────────────
    ascendant: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    planetary_positions: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    house_cusps: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    rashi_chart: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    navamsa_chart: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    dasha_data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    yogas: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    doshas: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    ayanamsa_value: Mapped[float | None] = mapped_column(Float, nullable=True)

    # ── Metadata ──────────────────────────────────────────────
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Relationship
    user = relationship("User", back_populates="kundalis")

    def __repr__(self) -> str:
        return f"<Kundali {self.full_name} — {self.date_of_birth}>"
