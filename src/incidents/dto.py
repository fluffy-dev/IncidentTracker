"""
Defines Data Transfer Objects (DTOs) for the Incidents module.
"""
from pydantic import BaseModel
from datetime import datetime

from src.incidents.enums import IncidentStatus, IncidentSource


class IncidentUpdateStatusDTO(BaseModel):
    """
    DTO for updating the status of an existing incident.
    """
    status: IncidentStatus


class IncidentDTO(BaseModel):
    """
    DTO for representing an incident in API responses.
    """
    id: int
    description: str
    status: IncidentStatus
    source: IncidentSource

    class Config:
        """Pydantic configuration to allow ORM model mapping."""
        from_attributes = True
