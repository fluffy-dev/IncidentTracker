"""
Service layer for incident business logic.
"""
from typing import List, Optional

from src.incidents.dto import IncidentCreateDTO
from src.libs.exceptions import PaginationError

from src.incidents.enums import IncidentStatus
from src.incidents.dto import IncidentUpdateStatusDTO, IncidentDTO
from src.incidents.entities import IncidentEntity
from src.incidents.dependencies.repository import IIncidentRepository

class IncidentService:
    """
    Service that orchestrates the business logic for managing incidents.

    Args:
        repo (IncidentRepository): The incident repository.
    """
    def __init__(self, repository: IIncidentRepository):
        self.repo = repository

    async def create_incident(self, dto: IncidentCreateDTO) -> IncidentDTO:
        """
        Handles the creation of a new incident.
        """
        entity = IncidentEntity(
            description=dto.description,
            source=dto.source,
        )
        return await self.repo.create(entity)

    async def get_all_incidents(self, status: Optional[IncidentStatus] = None, limit: Optional[int] = None, offset: Optional[int] = None) -> List[IncidentDTO]:
        """
        Retrieves a list of all incidents, applying optional filters.
        """
        if (limit is not None and limit < 0) or (offset is not None and offset < 0):
            raise PaginationError

        return await self.repo.get_list(
            status=status,
            limit=limit,
            offset=offset
        )

    async def update_incident_status(self, incident_id: int, dto: IncidentUpdateStatusDTO) -> Optional[IncidentDTO]:
        """
        Handles updating the status of an incident.
        """
        return await self.repo.update_status(incident_id, dto)

    async def delete_incident(self, incident_id: int) -> None:
        """
        Handles deleting an incident.
        """
        return await self.repo.delete(incident_id)