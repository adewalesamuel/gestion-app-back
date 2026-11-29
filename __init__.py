from flask import Flask
from flask_cors import CORS

from .model_registry import *
from .db import Base, engine, session
from .utils.error import handle_error
from .routes.auth import route as auth_route

from .routes.gu.article import route as article_route
from .routes.gu.category import route as category_route
from .routes.gu.condition_validation_step import route as condition_validation_step_route
from .routes.gu.config_assignation import route as config_assignation_route
from .routes.gu.demande import route as demande_route
from .routes.gu.demandestep import route as demandestep_route
from .routes.gu.demarche import route as demarche_route
from .routes.gu.document import route as gu_document_route
from .routes.gu.family import route as family_route
from .routes.gu.profile import route as profile_route
from .routes.gu.step import route as step_route
from .routes.gu.task import route as task_route
from .routes.gu.validatorstep import route as validatorstep_route
from .routes.gu.workflow import route as workflow_route
from .routes.gu.workflow_type import route as workflow_type_route

from .routes.in_.affectation_controle import route as affectation_controle_route
from .routes.in_.affectation_examen import route as affectation_examen_route
from .routes.in_.affectation_visite import route as affectation_visite_route
from .routes.in_.client import route as client_route
from .routes.in_.controle import route as controle_route
from .routes.in_.demande_permis import route as demande_permis_route
from .routes.in_.demande_visite import route as demande_visite_route
from .routes.in_.dossier_permis import route as dossier_permis_route
from .routes.in_.eleve import route as eleve_route
from .routes.in_.examen import route as examen_route
from .routes.in_.inscription_examen import route as inscription_examen_route
from .routes.in_.navire import route as navire_route
from .routes.in_.non_conformite import route as non_conformite_route
from .routes.in_.permis import route as permis_route
from .routes.in_.rapport_controle import route as rapport_controle_route
from .routes.in_.rapport_examen import route as rapport_examen_route
from .routes.in_.rapport_visite import route as rapport_visite_route
from .routes.in_.utilisateur import route as utilisateur_route
from .routes.in_.visite import route as visite_route

from .routes.re.creance import route as creance_route
from .routes.re.notification import route as notification_route
from .routes.re.ordre_recette import route as ordre_recette_route
from .routes.re.payment import route as payment_route
from .routes.re.payment_type import route as payment_type_route
from .routes.re.payment_type_field import route as payment_type_field_route
from .routes.re.piece_jointe import route as piece_jointe_route
from .routes.re.reclamation import route as reclamation_route
from .routes.re.reglement import route as reglement_route
from .routes.re.suivi_workflow import route as suivi_workflow_route

from .routes.rc.actif import route as actif_route
from .routes.rc.adresse import route as adresse_route
from .routes.rc.caracteristiques import route as caracteristiques_route
from .routes.rc.classification import route as classification_route
from .routes.rc.compte_bancaire import route as compte_bancaire_route
from .routes.rc.compte_exploitation import route as compte_exploitation_route
from .routes.rc.contact import route as contact_route
from .routes.rc.coque import route as coque_route
from .routes.rc.document import route as document_route
from .routes.rc.document_bord import route as document_bord_route
from .routes.rc.effectif import route as effectif_route
from .routes.rc.engin import route as engin_route
from .routes.rc.equipement_protection import route as equipement_protection_route
from .routes.rc.equipement_sauvetage import route as equipement_sauvetage_route
from .routes.rc.hygiene import route as hygiene_route
from .routes.rc.investissement import route as investissement_route
from .routes.rc.masse_salariale import route as masse_salariale_route
from .routes.rc.navigation_info import route as navigation_info_route
from .routes.rc.partenaire_commercial import route as partenaire_commercial_route
from .routes.rc.personne import route as personne_route
from .routes.rc.personne_morale import route as personne_morale_route
from .routes.rc.personne_physique import route as personne_physique_route
from .routes.rc.propulsion import route as propulsion_route
from .routes.rc.rendement import route as rendement_route
from .routes.rc.representant import route as representant_route

from .routes.um.account_role import route as account_role_route
from .routes.um.authority import route as authority_route
from .routes.um.bank import route as bank_route
from .routes.um.company_info import route as company_info_route
from .routes.um.contact import route as um_contact_route
from .routes.um.document import route as um_document_route
from .routes.um.filiation import route as filiation_route
from .routes.um.permission import route as permission_route
from .routes.um.profile import route as um_profile_route
from .routes.um.user import route as user_route


def create_app():
    app = Flask(__name__, instance_relative_config=True)

    app.config['DEBUG'] = True
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    CORS(app,supports_credentials=True)

    Base.metadata.create_all(engine)

    app.register_blueprint(auth_route)
    app.register_blueprint(article_route)
    app.register_blueprint(category_route)
    app.register_blueprint(condition_validation_step_route)
    app.register_blueprint(config_assignation_route)
    app.register_blueprint(demande_route)
    app.register_blueprint(demandestep_route)
    app.register_blueprint(demarche_route)
    app.register_blueprint(gu_document_route)
    app.register_blueprint(family_route)
    app.register_blueprint(profile_route)
    app.register_blueprint(step_route)
    app.register_blueprint(task_route)
    app.register_blueprint(validatorstep_route)
    app.register_blueprint(workflow_route)
    app.register_blueprint(workflow_type_route)
    app.register_blueprint(affectation_controle_route)
    app.register_blueprint(affectation_examen_route)
    app.register_blueprint(affectation_visite_route)
    app.register_blueprint(client_route)
    app.register_blueprint(controle_route)
    app.register_blueprint(demande_permis_route)
    app.register_blueprint(demande_visite_route)
    app.register_blueprint(dossier_permis_route)
    app.register_blueprint(eleve_route)
    app.register_blueprint(examen_route)
    app.register_blueprint(inscription_examen_route)
    app.register_blueprint(navire_route)
    app.register_blueprint(non_conformite_route)
    app.register_blueprint(permis_route)
    app.register_blueprint(rapport_controle_route)
    app.register_blueprint(rapport_examen_route)
    app.register_blueprint(rapport_visite_route)
    app.register_blueprint(utilisateur_route)
    app.register_blueprint(visite_route)
    app.register_blueprint(creance_route)
    app.register_blueprint(notification_route)
    app.register_blueprint(ordre_recette_route)
    app.register_blueprint(payment_route)
    app.register_blueprint(payment_type_route)
    app.register_blueprint(payment_type_field_route)
    app.register_blueprint(piece_jointe_route)
    app.register_blueprint(reclamation_route)
    app.register_blueprint(reglement_route)
    app.register_blueprint(suivi_workflow_route)
    app.register_blueprint(actif_route)
    app.register_blueprint(adresse_route)
    app.register_blueprint(caracteristiques_route)
    app.register_blueprint(classification_route)
    app.register_blueprint(compte_bancaire_route)
    app.register_blueprint(compte_exploitation_route)
    app.register_blueprint(contact_route)
    app.register_blueprint(coque_route)
    app.register_blueprint(document_route)
    app.register_blueprint(document_bord_route)
    app.register_blueprint(effectif_route)
    app.register_blueprint(engin_route)
    app.register_blueprint(equipement_protection_route)
    app.register_blueprint(equipement_sauvetage_route)
    app.register_blueprint(hygiene_route)
    app.register_blueprint(investissement_route)
    app.register_blueprint(masse_salariale_route)
    app.register_blueprint(navigation_info_route)
    app.register_blueprint(partenaire_commercial_route)
    app.register_blueprint(personne_route)
    app.register_blueprint(personne_morale_route)
    app.register_blueprint(personne_physique_route)
    app.register_blueprint(propulsion_route)
    app.register_blueprint(rendement_route)
    app.register_blueprint(representant_route)
    app.register_blueprint(account_role_route)
    app.register_blueprint(authority_route)
    app.register_blueprint(bank_route)
    app.register_blueprint(company_info_route)
    app.register_blueprint(um_contact_route)
    app.register_blueprint(um_document_route)
    app.register_blueprint(filiation_route)
    app.register_blueprint(permission_route)
    app.register_blueprint(um_profile_route)
    app.register_blueprint(user_route)

    app.register_error_handler(Exception, handle_error) # type: ignore

    @app.teardown_appcontext
    def shutdown_session(exception=None) -> None:
        session.remove()

    return app

app = create_app()