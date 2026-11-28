from typing import Any, List

from ....schemas.rc.classification import ClassificationSchema
from .abstraction import IClassificationFactory, IClassificationSerializer
from .entity import ClassificationEntity

class ClassificationSerializer(IClassificationSerializer):
	def __init__(self, factory: IClassificationFactory):
		self.schema = ClassificationSchema
		self.factory = factory

	def serialize(self, classification: ClassificationEntity):
		model = self.factory.entity_to_model(classification)
		return self.schema().dump(model)

	def serialize_many(
		self, classifications: List[ClassificationEntity]
	) -> Any:
		model_list = map(
			lambda classification: self.factory.entity_to_model(classification),
			classifications
		)
		return self.schema(many=True).dump(list(model_list))