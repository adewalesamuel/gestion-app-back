from typing import Any, List

from ....schemas.rc.personne import PersonneSchema
from .abstraction import IPersonneFactory, IPersonneSerializer
from .entity import PersonneEntity

class PersonneSerializer(IPersonneSerializer):
	def __init__(self, factory: IPersonneFactory):
		self.schema = PersonneSchema
		self.factory = factory

	def serialize(self, personne: PersonneEntity):
		model = self.factory.entity_to_model(personne)
		return self.schema().dump(model)

	def serialize_many(
		self, personnes: List[PersonneEntity]
	) -> Any:
		model_list = map(
			lambda personne: self.factory.entity_to_model(personne),
			personnes
		)
		return self.schema(many=True).dump(list(model_list))