from enum import Enum

class IncidentStatus(Enum):
    """Enumeration for the possible statuses of an incident."""
    OPEN = "open"
    INVESTIGATING = "investigating"
    RESOLVED = "resolved"
    CLOSED = "closed"


class IncidentSource(Enum):
    """Enumeration for the possible sources of an incident."""
    OPERATOR = "operator"
    MONITORING = "monitoring"
    PARTNER = "partner"