from typing import Any

from ....schemas.re.piece_jointe import PieceJointeSchema
from .abstraction import IPieceJointeValidator
from .entity import PieceJointeEntity

class PieceJointeValidator(IPieceJointeValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PieceJointeSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PieceJointeEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		piece_jointe = PieceJointeEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			url=data_to_dict.get('url', None),
			nom_fichier=data_to_dict.get('nom_fichier', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return piece_jointe