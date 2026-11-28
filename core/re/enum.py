from enum import Enum, auto


class WorkflowFollowupStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"


class NotificationType(Enum):
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"
    LETTER = "letter"


class SendStatus(Enum):
    PENDING = "pending"
    SENT = "sent"
    DELIVERED = "delivered"
    FAILED = "failed"


class ComplaintType(Enum):
    COMPLAINT = "complaint"
    SUGGESTION = "suggestion"
    REQUEST_FOR_INFO = "request_for_info"
    FEEDBACK = "feedback"


class SeverityLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ComplaintStatus(Enum):
    OPEN = "open"
    INVESTIGATING = "investigating"
    RESOLVED = "resolved"
    CLOSED = "closed"


class ClaimType(Enum):
    LOAN = "loan"
    INVOICE = "invoice"
    CHECK = "check"
    PROMISSORY_NOTE = "promissory_note"


class Currency(Enum):
    EUR = "EUR"
    USD = "USD"
    GBP = "GBP"
    CFP = "CFP"


class ClaimStatus(Enum):
    PENDING = "pending"
    UNDER_RECOVERY = "under_recovery"
    SETTLED = "settled"
    WRITTEN_OFF = "written_off"


class TaxpayerType(Enum):
    INDIVIDUAL = "individual"
    COMPANY = "company"
    ASSOCIATION = "association"
    GOVERNMENT = "government"


class ReceiptNature(Enum):
    TAX = "tax"
    FEE = "fee"
    FINE = "fine"
    PENALTY = "penalty"


class PaymentMethod(Enum):
    CHECK = "check"
    BANK_TRANSFER = "bank_transfer"
    CREDIT_CARD = "credit_card"
    CASH = "cash"


class PaymentLocation(Enum):
    OFFICE = "office"
    REMOTE = "remote"
    CLIENT_SITE = "client_site"
    BANK = "bank"


class SettlementStatus(Enum):
    PENDING = "pending"
    VALIDATED = "validated"
    RECONCILED = "reconciled"
    CANCELED = "canceled"


class PaymentSourceType(Enum):
    PAYER = "payer"
    GUARANTOR = "guarantor"
    SURETY = "surety"