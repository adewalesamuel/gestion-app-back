from typing import Any, List

from ....schemas.re.piece_jointe import PieceJointeSchema
from .abstraction import IPieceJointeFactory, IPieceJointeSerializer
from .entity import PieceJointeEntity

class PieceJointeSerializer(IPieceJointeSerializer):
	def __init__(self, factory: IPieceJointeFactory):
		self.schema = PieceJointeSchema
		self.factory = factory

	def serialize(self, piece_jointe: PieceJointeEntity):
		model = self.factory.entity_to_model(piece_jointe)
		return self.schema().dump(model)

	def serialize_many(
		self, piece_jointes: List[PieceJointeEntity]
	) -> Any:
		model_list = map(
			lambda piece_jointe: self.factory.entity_to_model(piece_jointe),
			piece_jointes
		)
		return self.schema(many=True).dump(list(model_list))