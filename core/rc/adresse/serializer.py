from typing import Any, List

from ....schemas.rc.adresse import AdresseSchema
from .abstraction import IAdresseFactory, IAdresseSerializer
from .entity import AdresseEntity

class AdresseSerializer(IAdresseSerializer):
	def __init__(self, factory: IAdresseFactory):
		self.schema = AdresseSchema
		self.factory = factory

	def serialize(self, adresse: AdresseEntity):
		model = self.factory.entity_to_model(adresse)
		return self.schema().dump(model)

	def serialize_many(
		self, adresses: List[AdresseEntity]
	) -> Any:
		model_list = map(
			lambda adresse: self.factory.entity_to_model(adresse),
			adresses
		)
		return self.schema(many=True).dump(list(model_list))