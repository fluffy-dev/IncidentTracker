"""
Repository layer for incident data access.
"""
from typing import List, Optional
from sqlalchemy import select, update, delete

from src.config.database import ISession

from src.incidents.dto import IncidentUpdateStatusDTO, IncidentDTO
from src.incidents.models.incident import IncidentModel
from src.incidents.exceptions import IncidentNotFound
from src.incidents.entities import IncidentEntity
from src.incidents.enums import IncidentStatus

class IncidentRepository:
    """
    Repository for all incident-related database operations.

    Args:
        session (AsyncSession): The database session for executing queries.
    """
    def __init__(self, session: ISession):
        self.session = session

    async def create(self, entity: IncidentEntity) -> IncidentDTO:
        """
        Creates a new incident record in the database.
        """
        incident = IncidentModel(
            description=entity.description,
            source=entity.source,
        )
        self.session.add(incident)
        await self.session.commit()
        await self.session.refresh(incident)

        return self._get_dto(incident)

    async def get_list(self, status: Optional[IncidentStatus] = None, limit: Optional[int] = None, offset: Optional[int] = None) -> List[IncidentDTO]:
        """
        Retrieves a list of incidents, with optional filtering by status.
        """
        stmt = select(IncidentModel).order_by(IncidentModel.created_at.desc()).limit(limit).offset(offset)
        if status:
            stmt = stmt.where(IncidentModel.status == status)
        result = await self.session.execute(stmt)
        instances = result.scalars().all()

        return [self._get_dto(instance) for instance in instances]

    async def get_by_id(self, incident_id: int) -> Optional[IncidentDTO]:
        """
        Retrieves a single incident by its ID.
        """
        instance = await self.session.get(IncidentModel, incident_id)

        if instance is None:
            raise IncidentNotFound

        return self._get_dto(instance)

    async def update_status(self, incident_id: int, dto: IncidentUpdateStatusDTO) -> Optional[IncidentDTO]:
        """
        Updates the status of a specific incident.
        """
        stmt = update(IncidentModel).values(**dto.model_dump()).filter_by(id=incident_id).returning(IncidentModel)
        result = await self.session.execute(stmt)
        await self.session.commit()
        instance = result.scalar_one_or_none()
        if instance is None:
            raise IncidentNotFound

        return self._get_dto(instance)

    async def delete(self, incident_id: int) -> None:
        """
        Deletes a single incident by its ID.
        """
        stmt = delete(IncidentModel).where(IncidentModel.id == incident_id)
        await self.session.execute(stmt)
        await self.session.commit()

    def _get_dto(self, instance: IncidentModel):
        """
        Helper function to transform an incident model into a DTO.
        """
        return IncidentDTO(
            id=instance.id,
            description=instance.description,
            status=instance.status,
            source=instance.source,
        )