from typing import Any, List

from ....schemas.in_.dossier_permis import DossierPermisSchema
from .abstraction import IDossierPermisFactory, IDossierPermisSerializer
from .entity import DossierPermisEntity

class DossierPermisSerializer(IDossierPermisSerializer):
	def __init__(self, factory: IDossierPermisFactory):
		self.schema = DossierPermisSchema
		self.factory = factory

	def serialize(self, dossier_permis: DossierPermisEntity):
		model = self.factory.entity_to_model(dossier_permis)
		return self.schema().dump(model)

	def serialize_many(
		self, dossier_permiss: List[DossierPermisEntity]
	) -> Any:
		model_list = map(
			lambda dossier_permis: self.factory.entity_to_model(dossier_permis),
			dossier_permiss
		)
		return self.schema(many=True).dump(list(model_list))