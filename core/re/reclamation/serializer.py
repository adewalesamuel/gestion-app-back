from typing import Any, List

from ....schemas.re.reclamation import ReclamationSchema
from .abstraction import IReclamationFactory, IReclamationSerializer
from .entity import ReclamationEntity

class ReclamationSerializer(IReclamationSerializer):
	def __init__(self, factory: IReclamationFactory):
		self.schema = ReclamationSchema
		self.factory = factory

	def serialize(self, reclamation: ReclamationEntity):
		model = self.factory.entity_to_model(reclamation)
		return self.schema().dump(model)

	def serialize_many(
		self, reclamations: List[ReclamationEntity]
	) -> Any:
		model_list = map(
			lambda reclamation: self.factory.entity_to_model(reclamation),
			reclamations
		)
		return self.schema(many=True).dump(list(model_list))