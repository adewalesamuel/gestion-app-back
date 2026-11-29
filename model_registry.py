from sqlalchemy.orm import relationship

from .db import mapper_registry
from .models.gu.profile import Profile
from .models.gu.workflow_type import WorkflowType
from .models.gu.step import Step
from .models.gu.workflow import Workflow
from .models.gu.condition_validation_step import ConditionValidationStep
from .models.gu.task import Task
from .models.gu.category import Category
from .models.gu.demandestep import DemandeStep
from .models.gu.demande import Demande
from .models.gu.demarche import Demarche
from .models.um.user import User
from .models.gu.family import Family
from .models.gu.article import Article
from .models.gu.config_assignation import ConfigAssignation
from .models.gu.validatorstep import ValidatorStep
from .models.gu.document import GU_Document

from .models.in_.client import Client
from .models.in_.navire import Navire
from .models.in_.demande_visite import DemandeVisite
from .models.in_.visite import Visite
from .models.in_.controle import Controle
from .models.in_.eleve import Eleve
from .models.in_.demande_permis import DemandePermis
from .models.in_.utilisateur import Utilisateur
from .models.in_.dossier_permis import DossierPermis
from .models.in_.examen import Examen
from .models.in_.affectation_visite import AffectationVisite
from .models.in_.rapport_visite import RapportVisite
from .models.in_.rapport_controle import RapportControle
from .models.in_.affectation_controle import AffectationControle
from .models.in_.non_conformite import NonConformite
from .models.in_.affectation_examen import AffectationExamen
from .models.in_.rapport_examen import RapportExamen
from .models.in_.inscription_examen import InscriptionExamen
from .models.in_.permis import Permis

from .models.rc.classification import Classification
from .models.rc.representant import Representant
from .models.rc.classification import Classification
from .models.rc.personne import Personne
from .models.rc.personne_physique import PersonnePhysique
from .models.rc.personne_morale import PersonneMorale
from .models.rc.engin import Engin

from .models.re.ordre_recette import OrdreRecette
from .models.re.payment_type import PaymentType
from .models.re.notification import Notification
from .models.re.suivi_workflow import SuiviWorkflow
from .models.re.piece_jointe import PieceJointe
from .models.re.creance import Creance
from .models.re.reglement import Reglement
from .models.re.reclamation import Reclamation
from .models.re.payment_type_field import PaymentTypeField

from .models.um.user import User
from .models.um.profile import UM_Profile
from .models.um.document import UM_Document
from .models.um.company_info import CompanyInfo
from .models.um.account_role import AccountRole
from .models.um.authority import Authority
from .models.um.contact import UM_Contact
from .models.um.filiation import Filiation
from .models.um.bank import Bank


Step.steps = relationship('Step', order_by = Step.id, back_populates = 'step')

Workflow.steps = relationship('Step', order_by = Step.id, back_populates = 'workflow')

Step.config_assignations = relationship('ConfigAssignation', order_by = ConfigAssignation.id, back_populates = 'step')

Profile.config_assignations = relationship('ConfigAssignation', order_by = ConfigAssignation.id, back_populates = 'profile')

Step.condition_validation_steps = relationship('ConditionValidationStep', order_by = ConditionValidationStep.id, back_populates = 'step')

Task.tasks = relationship('Task', order_by = Task.id, back_populates = 'task')

Category.categorys = relationship('Category', order_by = Category.id, back_populates = 'category')

DemandeStep.validatorsteps = relationship('ValidatorStep', order_by = ValidatorStep.id, back_populates = 'demandestep')

Demande.demandesteps = relationship('DemandeStep', order_by = DemandeStep.id, back_populates = 'demande')

Demarche.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'demarche')

Step.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'step')

User.demandes = relationship('Demande', order_by = Demande.id, back_populates = 'user')

Family.demarches = relationship('Demarche', order_by = Demarche.id, back_populates = 'family')

Family.familys = relationship('Family', order_by = Family.id, back_populates = 'family')

DemandeStep.documents = relationship('GU_Document', order_by = GU_Document.id, back_populates = 'demandestep')

Category.articles = relationship('Article', order_by = Article.id, back_populates = 'category')

User.articles = relationship('Article', order_by = Article.id, back_populates = 'user')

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

Classification.engins = relationship('Engin', order_by = Engin.id, back_populates = 'classification')

Personne.engins_proprietaire = relationship('Engin', order_by = Engin.id, back_populates = 'proprietaire', foreign_keys=[Engin.proprietaire_id])

Personne.engins_operateur = relationship('Engin', order_by = Engin.id, back_populates = 'operateur', foreign_keys=[Engin.operateur_id])



OrdreRecette.notifications = relationship('Notification', order_by = Notification.id, back_populates = 'ordre_recette')

OrdreRecette.suivi_workflows = relationship('SuiviWorkflow', order_by = SuiviWorkflow.id, back_populates = 'ordre_recette')

OrdreRecette.piece_jointes = relationship('PieceJointe', order_by = PieceJointe.id, back_populates = 'ordre_recette')

OrdreRecette.creances = relationship('Creance', order_by = Creance.id, back_populates = 'ordre_recette')

OrdreRecette.reglements = relationship('Reglement', order_by = Reglement.id, back_populates = 'ordre_recette')

OrdreRecette.reclamations = relationship('Reclamation', order_by = Reclamation.id, back_populates = 'ordre_recette')

PaymentType.payment_type_fields = relationship('PaymentTypeField', order_by = PaymentTypeField.id, back_populates = 'payment_type')


User.account_roles = relationship('AccountRole', order_by = AccountRole.id, back_populates = 'user')

User.authoritys = relationship('Authority', order_by = Authority.id, back_populates = 'user')

User.profiles = relationship('UM_Profile', order_by = UM_Profile.id, back_populates = 'user')

User.company_infos = relationship('CompanyInfo', order_by = CompanyInfo.id, back_populates = 'user')

UM_Profile.contacts = relationship('UM_Contact', order_by = UM_Contact.id, back_populates = 'profile')

CompanyInfo.contacts = relationship('UM_Contact', order_by = UM_Contact.id, back_populates = 'company_info')

UM_Profile.filiations = relationship('Filiation', order_by = Filiation.id, back_populates = 'profile')

UM_Profile.documents = relationship('UM_Document', order_by = UM_Document.id, back_populates = 'profile')

CompanyInfo.banks = relationship('Bank', order_by = Bank.id, back_populates = 'company_info')


mapper_registry.configure()