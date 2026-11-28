import dateutil
from datetime import datetime

from ....models.in_.eleve import Eleve
from .abstraction import IEleveFactory
from .entity import EleveEntity

class EleveFactory(IEleveFactory):
	def __int__(self):
		pass

	def entity_to_model(self, eleve: EleveEntity) -> Eleve:
		return Eleve(
			id=eleve.id,
			client_id=eleve.client_id,
			nom=eleve.nom,
			date_naissance=eleve.date_naissance,
			genre=eleve.genre,
			created_at=self.parse_str_to_date(eleve.created_at),
			updated_at=self.parse_str_to_date(eleve.updated_at),
			deleted_at=self.parse_str_to_date(eleve.deleted_at),
		)

	def model_to_entity(self, model: Eleve) -> EleveEntity:
		return EleveEntity(
			id=model.id,
			client_id=model.client_id,
			nom=model.nom,
			date_naissance=model.date_naissance,
			genre=model.genre,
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