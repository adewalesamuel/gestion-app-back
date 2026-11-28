from typing import Any, List

from ....schemas.in_.visite import VisiteSchema
from .abstraction import IVisiteFactory, IVisiteSerializer
from .entity import VisiteEntity

class VisiteSerializer(IVisiteSerializer):
	def __init__(self, factory: IVisiteFactory):
		self.schema = VisiteSchema
		self.factory = factory

	def serialize(self, visite: VisiteEntity):
		model = self.factory.entity_to_model(visite)
		return self.schema().dump(model)

	def serialize_many(
		self, visites: List[VisiteEntity]
	) -> Any:
		model_list = map(
			lambda visite: self.factory.entity_to_model(visite),
			visites
		)
		return self.schema(many=True).dump(list(model_list))