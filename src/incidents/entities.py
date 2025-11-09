from dataclasses import dataclass

from src.incidents.enums import IncidentSource

@dataclass
class IncidentEntity:
    description: str
    source: IncidentSource