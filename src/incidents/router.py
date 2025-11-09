"""
Defines the RESTful API endpoints for incident management.
"""
from typing import List, Optional
from fastapi import APIRouter, HTTPException, status

from src.incidents.dependencies.service import IIncidentService
from src.incidents.enums import IncidentStatus
from src.incidents.dto import IncidentUpdateStatusDTO, IncidentDTO, IncidentCreateDTO

router = APIRouter(prefix="/incidents", tags=["Incidents"])



@router.post("/", response_model=IncidentDTO, status_code=status.HTTP_201_CREATED)
async def create_incident(dto: IncidentCreateDTO, service: IIncidentService):
    """
    Creates a new incident record.
    """
    return await service.create_incident(dto)


@router.get("/", response_model=List[IncidentDTO], status_code=status.HTTP_200_OK)
async def get_incidents(service: IIncidentService, incident_status: Optional[IncidentStatus] = None, limit: Optional[int] = 100, offset: Optional[int] = 0) -> List[IncidentDTO]:
    """
    Retrieves a list of all incidents, with an optional filter by status.
    """
    return await service.get_all_incidents(incident_status, limit, offset)


@router.patch("/{incident_id}", response_model=IncidentDTO, status_code=status.HTTP_200_OK)
async def update_incident_status(incident_id: int, dto: IncidentUpdateStatusDTO, service: IIncidentService):
    """
    Updates the status of a specific incident by its ID.
    """
    updated_incident = await service.update_incident_status(incident_id, dto)
    if not updated_incident:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Incident with id {incident_id} not found."
        )
    return updated_incident

@router.delete("/{incident_id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT)
async def delete_incident(incident_id: int, service: IIncidentService):
    """
    Deletes an incident by its ID.
    """
    await service.delete_incident(incident_id)
