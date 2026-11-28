from enum import Enum, auto


class DemandeStatus(Enum):
    PENDING = "pending"
    CANCELED = "canceled"
    VALIDATED = "validated"

    def __str__(self) -> str:
        return self.value


class WorkflowType(Enum):
    DESIGN = "design"
    APPROVAL = "approval"
    REVIEW = "review"
    REJECTION = "rejection"

    def __str__(self) -> str:
        return self.value


class ValidatorStepStatus(Enum):
    PENDING = "pending"
    IN_REVIEW = "in_review"
    APPROVED = "approved"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return self.value


class ConditionValidationStatus(Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return self.value


class DocumentExigence(Enum):
    REQUIRED = "required"
    OPTIONAL = "optional"
    CONDITIONAL = "conditional"

    def __str__(self) -> str:
        return self.value


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELED = "canceled"

    def __str__(self) -> str:
        return self.value