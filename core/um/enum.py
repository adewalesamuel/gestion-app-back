from enum import Enum, auto


class UserStatus(Enum):
    PENDING_VERIFICATION = "pending_verification"
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"

    def __str__(self) -> str:
        return self.value


class FiliationRelationship(Enum):
    FATHER = "father"
    MOTHER = "mother"
    LEGAL_GUARDIAN = "legal_guardian"
    SPOUSE = "spouse"

    def __str__(self) -> str:
        return self.value


class DocumentType(Enum):
    ID_CARD = "id_card"
    PASSPORT = "passport"
    DRIVER_LICENSE = "driver_license"
    BIRTH_CERTIFICATE = "birth_certificate"


class ContactMethod(Enum):
    EMAIL = "email"
    PHONE = "phone"
    ADDRESS = "address"
    SOCIAL_MEDIA = "social_media"