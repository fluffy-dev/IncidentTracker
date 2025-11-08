from dataclasses import dataclass

from incidents.enums import IncidentSource

@dataclass
class IncidentEntity:
    description: str
    source: IncidentSource