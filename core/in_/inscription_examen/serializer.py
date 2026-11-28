from typing import Any, List

from ....schemas.in_.inscription_examen import InscriptionExamenSchema
from .abstraction import IInscriptionExamenFactory, IInscriptionExamenSerializer
from .entity import InscriptionExamenEntity

class InscriptionExamenSerializer(IInscriptionExamenSerializer):
	def __init__(self, factory: IInscriptionExamenFactory):
		self.schema = InscriptionExamenSchema
		self.factory = factory

	def serialize(self, inscription_examen: InscriptionExamenEntity):
		model = self.factory.entity_to_model(inscription_examen)
		return self.schema().dump(model)

	def serialize_many(
		self, inscription_examens: List[InscriptionExamenEntity]
	) -> Any:
		model_list = map(
			lambda inscription_examen: self.factory.entity_to_model(inscription_examen),
			inscription_examens
		)
		return self.schema(many=True).dump(list(model_list))