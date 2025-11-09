from fastapi import Depends
from typing import Annotated

from src.incidents.service import IncidentService

IIncidentService: type[IncidentService] = Annotated[IncidentService, Depends()]