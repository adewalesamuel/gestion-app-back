from typing import Any, List

from ....schemas.rc.personne_physique import PersonnePhysiqueSchema
from .abstraction import IPersonnePhysiqueFactory, IPersonnePhysiqueSerializer
from .entity import PersonnePhysiqueEntity

class PersonnePhysiqueSerializer(IPersonnePhysiqueSerializer):
	def __init__(self, factory: IPersonnePhysiqueFactory):
		self.schema = PersonnePhysiqueSchema
		self.factory = factory

	def serialize(self, personne_physique: PersonnePhysiqueEntity):
		model = self.factory.entity_to_model(personne_physique)
		return self.schema().dump(model)

	def serialize_many(
		self, personne_physiques: List[PersonnePhysiqueEntity]
	) -> Any:
		model_list = map(
			lambda personne_physique: self.factory.entity_to_model(personne_physique),
			personne_physiques
		)
		return self.schema(many=True).dump(list(model_list))