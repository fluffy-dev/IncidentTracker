from dataclasses import dataclass

from incidents.enums import IncidentSource

@dataclass
class Incident:
    description: str
    source: IncidentSource