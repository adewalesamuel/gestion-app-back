import dateutil
from datetime import datetime

from ....models.in_.rapport_examen import RapportExamen
from .abstraction import IRapportExamenFactory
from .entity import RapportExamenEntity

class RapportExamenFactory(IRapportExamenFactory):
	def __int__(self):
		pass

	def entity_to_model(self, rapport_examen: RapportExamenEntity) -> RapportExamen:
		return RapportExamen(
			id=rapport_examen.id,
			examen_id=rapport_examen.examen_id,
			utilisateur_id=rapport_examen.utilisateur_id,
			date_rapport=rapport_examen.date_rapport,
			url_document=rapport_examen.url_document,
			created_at=self.parse_str_to_date(rapport_examen.created_at),
			updated_at=self.parse_str_to_date(rapport_examen.updated_at),
			deleted_at=self.parse_str_to_date(rapport_examen.deleted_at),
		)

	def model_to_entity(self, model: RapportExamen) -> RapportExamenEntity:
		return RapportExamenEntity(
			id=model.id,
			examen_id=model.examen_id,
			utilisateur_id=model.utilisateur_id,
			date_rapport=model.date_rapport,
			url_document=model.url_document,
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