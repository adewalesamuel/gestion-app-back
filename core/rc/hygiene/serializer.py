from typing import Any, List

from ....schemas.rc.hygiene import HygieneSchema
from .abstraction import IHygieneFactory, IHygieneSerializer
from .entity import HygieneEntity

class HygieneSerializer(IHygieneSerializer):
	def __init__(self, factory: IHygieneFactory):
		self.schema = HygieneSchema
		self.factory = factory

	def serialize(self, hygiene: HygieneEntity):
		model = self.factory.entity_to_model(hygiene)
		return self.schema().dump(model)

	def serialize_many(
		self, hygienes: List[HygieneEntity]
	) -> Any:
		model_list = map(
			lambda hygiene: self.factory.entity_to_model(hygiene),
			hygienes
		)
		return self.schema(many=True).dump(list(model_list))