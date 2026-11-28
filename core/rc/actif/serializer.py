from typing import Any, List

from ....schemas.rc.actif import ActifSchema
from .abstraction import IActifFactory, IActifSerializer
from .entity import ActifEntity

class ActifSerializer(IActifSerializer):
	def __init__(self, factory: IActifFactory):
		self.schema = ActifSchema
		self.factory = factory

	def serialize(self, actif: ActifEntity):
		model = self.factory.entity_to_model(actif)
		return self.schema().dump(model)

	def serialize_many(
		self, actifs: List[ActifEntity]
	) -> Any:
		model_list = map(
			lambda actif: self.factory.entity_to_model(actif),
			actifs
		)
		return self.schema(many=True).dump(list(model_list))