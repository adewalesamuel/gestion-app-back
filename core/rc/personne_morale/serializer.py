from typing import Any, List

from ....schemas.rc.personne_morale import PersonneMoraleSchema
from .abstraction import IPersonneMoraleFactory, IPersonneMoraleSerializer
from .entity import PersonneMoraleEntity

class PersonneMoraleSerializer(IPersonneMoraleSerializer):
	def __init__(self, factory: IPersonneMoraleFactory):
		self.schema = PersonneMoraleSchema
		self.factory = factory

	def serialize(self, personne_morale: PersonneMoraleEntity):
		model = self.factory.entity_to_model(personne_morale)
		return self.schema().dump(model)

	def serialize_many(
		self, personne_morales: List[PersonneMoraleEntity]
	) -> Any:
		model_list = map(
			lambda personne_morale: self.factory.entity_to_model(personne_morale),
			personne_morales
		)
		return self.schema(many=True).dump(list(model_list))