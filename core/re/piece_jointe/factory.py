import dateutil
from datetime import datetime

from ....models.re.piece_jointe import PieceJointe
from .abstraction import IPieceJointeFactory
from .entity import PieceJointeEntity

class PieceJointeFactory(IPieceJointeFactory):
	def __int__(self):
		pass

	def entity_to_model(self, piece_jointe: PieceJointeEntity) -> PieceJointe:
		return PieceJointe(
			id=piece_jointe.id,
			ordre_recette_id=piece_jointe.ordre_recette_id,
			url=piece_jointe.url,
			nom_fichier=piece_jointe.nom_fichier,
			created_at=self.parse_str_to_date(piece_jointe.created_at),
			updated_at=self.parse_str_to_date(piece_jointe.updated_at),
			deleted_at=self.parse_str_to_date(piece_jointe.deleted_at),
		)

	def model_to_entity(self, model: PieceJointe) -> PieceJointeEntity:
		return PieceJointeEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			url=model.url,
			nom_fichier=model.nom_fichier,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None