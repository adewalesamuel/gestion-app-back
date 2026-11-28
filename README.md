# Gestion App Backend

Flask backend application for gestion management system.

## Framework

- Flask - Python web framework
- SQLAlchemy - ORM for database operations
- Python 3.13 - Programming language

## Installation

git clone <repository-url>
cd gestion-app-back
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

## Running the Project

flask run
# or
python app.py

Available at http://127.0.0.1:5000

## Folder Structure

core/
├── __init__.py - Package initialization
├── auth/ - Authentication module
├── gu/ - Gestion module
│   ├── __init__.py
│   ├── enum.py - Enum classes: DemandeStatus, WorkflowType, ValidatorStepStatus, ConditionValidationStatus, DocumentExigence, TaskStatus
│   ├── article/ - Article-related entities
│   ├── category/ - Category entities
│   ├── condition_validation_step/ - Validation step entities
│   ├── config_assignation/ - Configuration assignment entities
│   ├── demarche/ - Demarche (process) entities
│   ├── demandestep/ - DemandeStep entities
│   ├── document/ - Document entities
│   ├── family/ - Family entities
│   ├── profile/ - Profile entities
│   ├── step/ - Step entities
│   ├── task/ - Task entities
│   ├── validatorstep/ - ValidatorStep entities
│   └── workflow/ - Workflow entities
│       └── workflow_type.py
├── in_/ - Internship/Field module
│   ├── __init__.py
│   ├── enum.py - Enum classes: Genre, PermitStatus, ControlStatus, VesselType, ClientType, PermitType, VisitStatus, ExamType, ExamStatus, NonConformitySeverity, NonConformityStatus
│   ├── eleve/ - Student entities
│   ├── dossier_permis/ - Permit dossier entities
│   ├── demande_permis/ - Permit request entities
│   ├── controle/ - Control entities
│   ├── navire/ - Vessel entities
│   ├── client/ - Client entities
│   ├── permis/ - Permit entities
│   ├── demande_visite/ - Visit request entities
│   ├── visite/ - Visit entities
│   ├── examen/ - Exam entities
│   └── non_conformite/ - Non-conformity entities
├── rc/ - Resources/Characteristics module
│   ├── __init__.py
│   ├── enum.py - Enum classes: AssetType, AssetCategory, AssetPropriety, EngineType, HullType, PersonEntityType, BloodType, DocumentNature, CommercialActivityType
│   ├── actif/ - Asset entities
│   ├── engin/ - Engine entities
│   ├── coque/ - Hull entities
│   ├── personne_physique/ - Physical person entities
│   ├── personne/ - Person entities
│   ├── document_bord/ - Board document entities
│   ├── compte_bancaire/ - Bank account entities
│   ├── masse_salariale/ - Payroll entities
│   ├── actif/ - Asset entities
│   ├── engin/ - Engine entities
│   ├── navigation_info/ - Navigation information entities
│   ├── equipement_sauvetage/ - Safety equipment entities
│   ├── equipement_protection/ - Protection equipment entities
│   ├── personne_morale/ - Legal person entities
│   └── partenaire_commercial/ - Commercial partner entities
├── re/ - Reporting/Finance module
│   ├── __init__.py
│   ├── enum.py - Enum classes: WorkflowFollowupStatus, NotificationType, SendStatus, ComplaintType, SeverityLevel, ComplaintStatus, ClaimType, Currency, ClaimStatus, TaxpayerType, ReceiptNature, PaymentMethod, PaymentLocation, SettlementStatus, PaymentSourceType
│   ├── suivi_workflow/ - Workflow follow-up entities
│   ├── notification/ - Notification entities
│   ├── reclamation/ - Complaint entities
│   ├── creance/ - Claim entities
│   ├── ordre_recette/ - Revenue collection entities
│   ├── reglement/ - Settlement entities
│   ├── payment/ - Payment entities
│   ├── payment_type/ - Payment type entities
│   ├── payment_type_field/ - Payment type field entities
│   └── piece_jointe/ - Attachment entities
├── um/ - User Management module
│   ├── __init__.py
│   ├── enum.py - Enum classes: UserStatus, FiliationRelationship, DocumentType, ContactMethod
│   ├── user/ - User entities
│   ├── company_info/ - Company information entities
│   ├── permission/ - Permission entities
│   ├── profile/ - Profile entities
│   ├── bank/ - Bank entities
│   ├── filiation/ - Filiation entities
│   ├── document/ - Document entities
│   └── contact/ - Contact entities
├── database/ - Database configuration and migrations
├── libs/ - Libraries and utilities
├── models/ - SQLAlchemy model definitions
│   ├── gu/ - Gestion models
│   ├── in_/ - Internship models
│   ├── rc/ - Resources models
│   ├── re/ - Reporting models
│   └── um/ - User management models
├── routes/ - API routes
├── schemas/ - Marshmallow schemas for serialization
└── tests/ - Test files