"""
Defines the SQLAlchemy ORM models for the application.
"""
from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column

from src.libs.base_model import Base
from src.incidents.enums import IncidentStatus, IncidentSource


class IncidentModel(Base):
    """
    SQLAlchemy model for an incident.

    Attributes:
        description (Mapped[str]): The text description of the incident.
        status (Mapped[IncidentStatus]): The current status of the incident.
        source (Mapped[IncidentSource]): The source system or user that
            reported the incident.
    """
    __tablename__ = "incidents"

    description: Mapped[str] = mapped_column(String)
    status: Mapped[IncidentStatus] = mapped_column(
        Enum(IncidentStatus, name="incident_status_enum"),
        default=IncidentStatus.OPEN,
        nullable=False
    )
    source: Mapped[IncidentSource] = mapped_column(
        Enum(IncidentSource, name="incident_source_enum"),
        nullable=False
    )

