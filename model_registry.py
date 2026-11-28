from sqlalchemy.orm import relationship

from .db import mapper_registry
from .models.profile import Profile
from .models.workflow_type import WorkflowType
from .models.step import Step
from .models.workflow import Workflow
from .models.step import Step
from .models.profile import Profile
from .models.step import Step
from .models.condition_validation_step import ConditionValidationStep
from .models.task import Task
from .models.category import Category
from .models.demandestep import Demandestep
from .models.demande import Demande
from .models.demarche import Demarche
from .models.demande import Demande
from .models.step import Step
from .models.user import User
from .models.payment import Payment
from .models.family import Family
from .models.parentDemarche import ParentDemarche
from .models.family import Family
from .models.demandestep import Demandestep
from .models.category import Category
from .models.user import User
from .models.article import Article

from .models.client import Client
from .models.client import Client
from .models.client import Client
from .models.navire import Navire
from .models.demande_visite import DemandeVisite
from .models.navire import Navire
from .models.visite import Visite
from .models.utilisateur import Utilisateur
from .models.visite import Visite
from .models.utilisateur import Utilisateur
from .models.navire import Navire
from .models.controle import Controle
from .models.utilisateur import Utilisateur
from .models.controle import Controle
from .models.utilisateur import Utilisateur
from .models.rapport_visite import RapportVisite
from .models.client import Client
from .models.demande_permis import DemandePermis
from .models.eleve import Eleve
from .models.demande_permis import DemandePermis
from .models.examen import Examen
from .models.utilisateur import Utilisateur
from .models.examen import Examen
from .models.utilisateur import Utilisateur
from .models.examen import Examen
from .models.dossier_permis import DossierPermis
from .models.dossier_permis import DossierPermis
from .models.examen import Examen

from .models.classification import Classification
from .models.classification import Classification
from .models.classification import Classification
from .models.representant import Representant
from .models.classification import Classification
from .models.proprietaire import Proprietaire
from .models.operateur import Operateur
from .models.classification import Classification

from .models.ordre_recette import OrdreRecette
from .models.ordre_recette import OrdreRecette
from .models.ordre_recette import OrdreRecette
from .models.ordre_recette import OrdreRecette
from .models.ordre_recette import OrdreRecette
from .models.ordre_recette import OrdreRecette
from .models.payment_type import PaymentType

from .models.user import User
from .models.user import User
from .models.user import User
from .models.account import Account
from .models.profile import Profile
from .models.company_info import CompanyInfo
from .models.profile import Profile
from .models.profile import Profile
from .models.company_info import CompanyInfo


Profile.profiles = relationship('Profile', order_by = Profile.id, back_populates = 'profile')

Step.steps = relationship('Step', order_by = Step.id, back_populates = 'step')

Workflow.steps = relationship('Step', order_by = Step.id, back_populates = 'workflow')

Step.config_assignations = relationship('ConfigAssignation', order_by = ConfigAssignation.id, back_populates = 'step')

Profile.config_assignations = relationship('ConfigAssignation', order_by = ConfigAssignation.id, back_populates = 'profile')

Step.condition_validation_steps = relationship('ConditionValidationStep', order_by = ConditionValidationStep.id, back_populates = 'step')

ConditionValidationStep.condition_validation_steps = relationship('ConditionValidationStep', order_by = ConditionValidationStep.id, back_populates = 'condition_validation_step')

Task.tasks = relationship('Task', order_by = Task.id, back_populates = 'task')

Category.categorys = relationship('Category', order_by = Category.id, back_populates = 'category')

Demandestep.validatorsteps = relationship('ValidatorStep', order_by = ValidatorStep.id, back_populates = 'demandestep')

Demande.demandesteps = relationship('DemandeStep', order_by = DemandeStep.id, back_populates = 'demande')

Demarche.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'demarche')

Demande.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'demande')

Step.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'step')

User.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'user')

Family.demarches = relationship('Demarche', order_by = Demarche.id, back_populates = 'family')

ParentDemarche.demarches = relationship('Demarche', order_by = Demarche.id, back_populates = 'parentDemarche')

Family.familys = relationship('Family', order_by = Family.id, back_populates = 'family')

Demandestep.documents = relationship('Document', order_by = Document.id, back_populates = 'demandestep')

Category.articles = relationship('Article', order_by = Article.id, back_populates = 'category')

User.articles = relationship('Article', order_by = Article.id, back_populates = 'user')

Article.articles = relationship('Article', order_by = Article.id, back_populates = 'article')

Client.eleves = relationship('Eleve', order_by = Eleve.id, back_populates = 'client')

Client.navires = relationship('Navire', order_by = Navire.id, back_populates = 'client')

Client.demande_visites = relationship('DemandeVisite', order_by = DemandeVisite.id, back_populates = 'client')

Navire.demande_visites = relationship('DemandeVisite', order_by = DemandeVisite.id, back_populates = 'navire')

DemandeVisite.visites = relationship('Visite', order_by = Visite.id, back_populates = 'demande_visite')

Navire.visites = relationship('Visite', order_by = Visite.id, back_populates = 'navire')

Visite.affectation_visites = relationship('AffectationVisite', order_by = AffectationVisite.id, back_populates = 'visite')

Utilisateur.affectation_visites = relationship('AffectationVisite', order_by = AffectationVisite.id, back_populates = 'utilisateur')

Visite.rapport_visites = relationship('RapportVisite', order_by = RapportVisite.id, back_populates = 'visite')

Utilisateur.rapport_visites = relationship('RapportVisite', order_by = RapportVisite.id, back_populates = 'utilisateur')

Navire.controles = relationship('Controle', order_by = Controle.id, back_populates = 'navire')

Controle.rapport_controles = relationship('RapportControle', order_by = RapportControle.id, back_populates = 'controle')

Utilisateur.rapport_controles = relationship('RapportControle', order_by = RapportControle.id, back_populates = 'utilisateur')

Controle.affectation_controles = relationship('AffectationControle', order_by = AffectationControle.id, back_populates = 'controle')

Utilisateur.affectation_controles = relationship('AffectationControle', order_by = AffectationControle.id, back_populates = 'utilisateur')

RapportVisite.non_conformites = relationship('NonConformite', order_by = NonConformite.id, back_populates = 'rapport_visite')

Client.demande_permiss = relationship('DemandePermis', order_by = DemandePermis.id, back_populates = 'client')

DemandePermis.dossier_permiss = relationship('DossierPermis', order_by = DossierPermis.id, back_populates = 'demande_permis')

Eleve.dossier_permiss = relationship('DossierPermis', order_by = DossierPermis.id, back_populates = 'eleve')

DemandePermis.examens = relationship('Examen', order_by = Examen.id, back_populates = 'demande_permis')

Examen.affectation_examens = relationship('AffectationExamen', order_by = AffectationExamen.id, back_populates = 'examen')

Utilisateur.affectation_examens = relationship('AffectationExamen', order_by = AffectationExamen.id, back_populates = 'utilisateur')

Examen.rapport_examens = relationship('RapportExamen', order_by = RapportExamen.id, back_populates = 'examen')

Utilisateur.rapport_examens = relationship('RapportExamen', order_by = RapportExamen.id, back_populates = 'utilisateur')

Examen.inscription_examens = relationship('InscriptionExamen', order_by = InscriptionExamen.id, back_populates = 'examen')

DossierPermis.inscription_examens = relationship('InscriptionExamen', order_by = InscriptionExamen.id, back_populates = 'dossier_permis')

DossierPermis.permiss = relationship('Permis', order_by = Permis.id, back_populates = 'dossier_permis')

Examen.permiss = relationship('Permis', order_by = Permis.id, back_populates = 'examen')


Classification.personnes = relationship('Personne', order_by = Personne.id, back_populates = 'classification')

Classification.personne_physiques = relationship('PersonnePhysique', order_by = PersonnePhysique.id, back_populates = 'classification')

Classification.personne_morales = relationship('PersonneMorale', order_by = PersonneMorale.id, back_populates = 'classification')

Representant.representants = relationship('Representant', order_by = Representant.id, back_populates = 'representant')

Classification.engins = relationship('Engin', order_by = Engin.id, back_populates = 'classification')

Proprietaire.engins = relationship('Engin', order_by = Engin.id, back_populates = 'proprietaire')

Operateur.engins = relationship('Engin', order_by = Engin.id, back_populates = 'operateur')

Classification.classifications = relationship('Classification', order_by = Classification.id, back_populates = 'classification')


OrdreRecette.notifications = relationship('Notification', order_by = Notification.id, back_populates = 'ordre_recette')

OrdreRecette.suivi_workflows = relationship('SuiviWorkflow', order_by = SuiviWorkflow.id, back_populates = 'ordre_recette')

OrdreRecette.piece_jointes = relationship('PieceJointe', order_by = PieceJointe.id, back_populates = 'ordre_recette')

OrdreRecette.creances = relationship('Creance', order_by = Creance.id, back_populates = 'ordre_recette')

OrdreRecette.reglements = relationship('Reglement', order_by = Reglement.id, back_populates = 'ordre_recette')

OrdreRecette.reclamations = relationship('Reclamation', order_by = Reclamation.id, back_populates = 'ordre_recette')

PaymentType.payment_type_fields = relationship('PaymentTypeField', order_by = PaymentTypeField.id, back_populates = 'payment_type')


User.account_roles = relationship('AccountRole', order_by = AccountRole.id, back_populates = 'user')

User.authoritys = relationship('Authority', order_by = Authority.id, back_populates = 'user')

User.profiles = relationship('Profile', order_by = Profile.id, back_populates = 'user')

Account.company_infos = relationship('CompanyInfo', order_by = CompanyInfo.id, back_populates = 'account')

Profile.contacts = relationship('Contact', order_by = Contact.id, back_populates = 'profile')

CompanyInfo.contacts = relationship('Contact', order_by = Contact.id, back_populates = 'company_info')

Profile.documents = relationship('Document', order_by = Document.id, back_populates = 'profile')

Profile.filiations = relationship('Filiation', order_by = Filiation.id, back_populates = 'profile')

CompanyInfo.banks = relationship('Bank', order_by = Bank.id, back_populates = 'company_info')


mapper_registry.configure()