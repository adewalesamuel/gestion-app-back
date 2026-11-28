from typing import Any, List

from ....schemas.in_.utilisateur import UtilisateurSchema
from .abstraction import IUtilisateurFactory, IUtilisateurSerializer
from .entity import UtilisateurEntity

class UtilisateurSerializer(IUtilisateurSerializer):
	def __init__(self, factory: IUtilisateurFactory):
		self.schema = UtilisateurSchema
		self.factory = factory

	def serialize(self, utilisateur: UtilisateurEntity):
		model = self.factory.entity_to_model(utilisateur)
		return self.schema().dump(model)

	def serialize_many(
		self, utilisateurs: List[UtilisateurEntity]
	) -> Any:
		model_list = map(
			lambda utilisateur: self.factory.entity_to_model(utilisateur),
			utilisateurs
		)
		return self.schema(many=True).dump(list(model_list))