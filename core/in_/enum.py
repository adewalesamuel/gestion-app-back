from enum import Enum, auto


class Genre(Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"
    PREFER_NOT_SAY = "prefer_not_say"

    def __str__(self) -> str:
        return self.value


class PermitStatus(Enum):
    PENDING = "pending"
    UNDER_REVIEW = "under_review"
    APPROVED = "approved"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return self.value


class ControlStatus(Enum):
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELED = "canceled"

    def __str__(self) -> str:
        return self.value


class VesselType(Enum):
    SAIL = "sail"
    MOTOR = "motor"
    STEAM = "steam"
    ELECTRIC = "electric"

    def __str__(self) -> str:
        return self.value


class ClientType(Enum):
    INDIVIDUAL = "individual"
    CORPORATE = "corporate"
    GOVERNMENT = "government"
    PARTNER = "partner"


class PermitType(Enum):
    DRIVING = "driving"
    NAVIGATION = "navigation"
    COMMERCIAL = "commercial"
    SPECIAL = "special"


class VisitStatus(Enum):
    PENDING = "pending"
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELED = "canceled"

    def __str__(self) -> str:
        return self.value


class ExamType(Enum):
    WRITTEN = "written"
    ORAL = "oral"
    PRACTICAL = "practical"
    COMPUTER = "computer"


class ExamStatus(Enum):
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    GRADED = "graded"
    CANCELED = "canceled"


class NonConformitySeverity(Enum):
    MINOR = "minor"
    MAJOR = "major"
    CRITICAL = "critical"
    CRITICALEST = "criticalest"

    def __str__(self) -> str:
        return self.value


class NonConformityStatus(Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

    def __str__(self) -> str:
        return self.value