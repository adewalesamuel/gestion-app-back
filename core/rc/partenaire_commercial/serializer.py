from typing import Any, List

from ....schemas.rc.partenaire_commercial import PartenaireCommercialSchema
from .abstraction import IPartenaireCommercialFactory, IPartenaireCommercialSerializer
from .entity import PartenaireCommercialEntity

class PartenaireCommercialSerializer(IPartenaireCommercialSerializer):
	def __init__(self, factory: IPartenaireCommercialFactory):
		self.schema = PartenaireCommercialSchema
		self.factory = factory

	def serialize(self, partenaire_commercial: PartenaireCommercialEntity):
		model = self.factory.entity_to_model(partenaire_commercial)
		return self.schema().dump(model)

	def serialize_many(
		self, partenaire_commercials: List[PartenaireCommercialEntity]
	) -> Any:
		model_list = map(
			lambda partenaire_commercial: self.factory.entity_to_model(partenaire_commercial),
			partenaire_commercials
		)
		return self.schema(many=True).dump(list(model_list))