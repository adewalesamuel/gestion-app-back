import dateutil
from datetime import datetime

from ....models.in_.rapport_controle import RapportControle
from .abstraction import IRapportControleFactory
from .entity import RapportControleEntity

class RapportControleFactory(IRapportControleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, rapport_controle: RapportControleEntity) -> RapportControle:
		return RapportControle(
			id=rapport_controle.id,
			controle_id=rapport_controle.controle_id,
			utilisateur_id=rapport_controle.utilisateur_id,
			date_rapport=rapport_controle.date_rapport,
			observations=rapport_controle.observations,
			url_document=rapport_controle.url_document,
			created_at=self.parse_str_to_date(rapport_controle.created_at),
			updated_at=self.parse_str_to_date(rapport_controle.updated_at),
			deleted_at=self.parse_str_to_date(rapport_controle.deleted_at),
		)

	def model_to_entity(self, model: RapportControle) -> RapportControleEntity:
		return RapportControleEntity(
			id=model.id,
			controle_id=model.controle_id,
			utilisateur_id=model.utilisateur_id,
			date_rapport=model.date_rapport,
			observations=model.observations,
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