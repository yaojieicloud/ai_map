from datetime import datetime

from sqlalchemy import (
    Boolean,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


def _now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Base(DeclarativeBase):
    pass


class Spot(Base):
    __tablename__ = "spots"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    lat: Mapped[float] = mapped_column(Float, nullable=False)
    lng: Mapped[float] = mapped_column(Float, nullable=False)
    province: Mapped[str] = mapped_column(String(40), default="")
    category: Mapped[str] = mapped_column(String(40), default="其他")
    description: Mapped[str] = mapped_column(Text, default="")
    addr: Mapped[str] = mapped_column(String(200), default="")
    verified: Mapped[bool] = mapped_column(Boolean, default=False)
    favorited: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[str] = mapped_column(String(24), default=_now)
    updated_at: Mapped[str] = mapped_column(String(24), default=_now)


class Visit(Base):
    __tablename__ = "visits"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    spot_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("spots.id", ondelete="CASCADE"), nullable=False
    )
    visited_on: Mapped[str] = mapped_column(String(12), nullable=False)
    distance: Mapped[float | None] = mapped_column(Float, default=None)
    weather: Mapped[str] = mapped_column(String(40), default="")
    note: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[str] = mapped_column(String(24), default=_now)


class BanZone(Base):
    __tablename__ = "ban_zones"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    type: Mapped[str] = mapped_column(String(20), default="限摩")
    adcodes: Mapped[str] = mapped_column(Text, default="[]")  # JSON 数组
    boundary: Mapped[str] = mapped_column(Text, default="[]")  # JSON polygon 数组
    desc: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[str] = mapped_column(String(24), default=_now)
    updated_at: Mapped[str] = mapped_column(String(24), default=_now)


class Route(Base):
    __tablename__ = "routes"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    origin: Mapped[str] = mapped_column(Text, default="null")  # JSON | null
    destination: Mapped[str] = mapped_column(Text, default="null")
    waypoints: Mapped[str] = mapped_column(Text, default="[]")  # JSON 数组
    nav_waypoints: Mapped[str] = mapped_column(Text, default="[]")  # JSON 数组(沿真实路线加密的导航钉点)
    mode: Mapped[str] = mapped_column(String(20), default="风景优先")
    created_at: Mapped[str] = mapped_column(String(24), default=_now)
    updated_at: Mapped[str] = mapped_column(String(24), default=_now)


class PlanJob(Base):
    __tablename__ = "plan_jobs"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    status: Mapped[str] = mapped_column(String(12), default="running")
    request: Mapped[str] = mapped_column(Text, default="{}")
    result: Mapped[str] = mapped_column(Text, default="null")
    error: Mapped[str] = mapped_column(Text, default="")
    step: Mapped[str] = mapped_column(String(120), default="排队中")
    created_at: Mapped[str] = mapped_column(String(24), default=_now)
    updated_at: Mapped[str] = mapped_column(String(24), default=_now)
