from enum import Enum, auto


class AssetType(Enum):
    VEHICLE = "vehicle"
    EQUIPMENT = "equipment"
    PROPERTY = "property"
    INVENTORY = "inventory"


class AssetCategory(Enum):
    RAW_MATERIAL = "raw_material"
    FINISHED_GOOD = "finished_good"
    CONSUMABLE = "consumable"
    EQUIPMENT = "equipment"


class AssetPropriety(Enum):
    OWNED = "owned"
    LEASED = "leased"
    RENTED = "rented"
    DONATED = "donated"


class EngineType(Enum):
    ENGINE = "engine"
    MOTOR = "motor"
    TURBINE = "turbine"
    GENERATOR = "generator"


class HullType(Enum):
    FIBERGLASS = "fiberglass"
    ALUMINUM = "aluminum"
    STEEL = "steel"
    COMPOSITE = "composite"


class PersonEntityType(Enum):
    PHYSICAL = "physical"
    LEGAL = "legal"
    REPRESENTATIVE = "representative"


class BloodType(Enum):
    A_POS = "A+"
    A_NEG = "A-"
    B_POS = "B+"
    B_NEG = "B-"
    AB_POS = "AB+"
    AB_NEG = "AB-"
    O_POS = "O+"
    O_NEG = "O-"


class DocumentNature(Enum):
    ID_CARD = "id_card"
    PASSPORT = "passport"
    DRIVERS_LICENSE = "driver_license"
    NATIONAL_ID = "national_id"


class CommercialActivityType(Enum):
    SUPPLIER = "supplier"
    CUSTOMER = "customer"
    DISTRIBUTOR = "distributor"
    PARTNER = "partner"