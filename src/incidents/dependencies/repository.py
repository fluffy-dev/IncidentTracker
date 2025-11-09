from fastapi import Depends
from typing import Annotated

from src.incidents.repository.incident import IncidentRepository

IIncidentRepository: type[IncidentRepository] = Annotated[IncidentRepository, Depends()]