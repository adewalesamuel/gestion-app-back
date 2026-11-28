from typing import Any

from ....schemas.in_.utilisateur import UtilisateurSchema
from .abstraction import IUtilisateurValidator
from .entity import UtilisateurEntity

class UtilisateurValidator(IUtilisateurValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = UtilisateurSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> UtilisateurEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		utilisateur = UtilisateurEntity(
			id=None,
			identifiant=data_to_dict.get('identifiant', None),
			nom_complet=data_to_dict.get('nom_complet', None),
			role=data_to_dict.get('role', None),
			email=data_to_dict.get('email', None),
			mot_de_passe=data_to_dict.get('mot_de_passe', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return utilisateur