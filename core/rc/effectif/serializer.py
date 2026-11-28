from typing import Any, List

from ....schemas.rc.effectif import EffectifSchema
from .abstraction import IEffectifFactory, IEffectifSerializer
from .entity import EffectifEntity

class EffectifSerializer(IEffectifSerializer):
	def __init__(self, factory: IEffectifFactory):
		self.schema = EffectifSchema
		self.factory = factory

	def serialize(self, effectif: EffectifEntity):
		model = self.factory.entity_to_model(effectif)
		return self.schema().dump(model)

	def serialize_many(
		self, effectifs: List[EffectifEntity]
	) -> Any:
		model_list = map(
			lambda effectif: self.factory.entity_to_model(effectif),
			effectifs
		)
		return self.schema(many=True).dump(list(model_list))