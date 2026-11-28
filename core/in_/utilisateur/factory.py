import dateutil
from datetime import datetime

from ....models.in_.utilisateur import Utilisateur
from .abstraction import IUtilisateurFactory
from .entity import UtilisateurEntity

class UtilisateurFactory(IUtilisateurFactory):
	def __int__(self):
		pass

	def entity_to_model(self, utilisateur: UtilisateurEntity) -> Utilisateur:
		return Utilisateur(
			id=utilisateur.id,
			identifiant=utilisateur.identifiant,
			nom_complet=utilisateur.nom_complet,
			role=utilisateur.role,
			email=utilisateur.email,
			mot_de_passe=utilisateur.mot_de_passe,
			created_at=self.parse_str_to_date(utilisateur.created_at),
			updated_at=self.parse_str_to_date(utilisateur.updated_at),
			deleted_at=self.parse_str_to_date(utilisateur.deleted_at),
		)

	def model_to_entity(self, model: Utilisateur) -> UtilisateurEntity:
		return UtilisateurEntity(
			id=model.id,
			identifiant=model.identifiant,
			nom_complet=model.nom_complet,
			role=model.role,
			email=model.email,
			mot_de_passe=model.mot_de_passe,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None