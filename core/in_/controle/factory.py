import dateutil
from datetime import datetime

from ....models.in_.controle import Controle
from .abstraction import IControleFactory
from .entity import ControleEntity

class ControleFactory(IControleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, controle: ControleEntity) -> Controle:
		return Controle(
			id=controle.id,
			navire_id=controle.navire_id,
			date_controle=controle.date_controle,
			statut=controle.statut,
			motif=controle.motif,
			created_at=self.parse_str_to_date(controle.created_at),
			updated_at=self.parse_str_to_date(controle.updated_at),
			deleted_at=self.parse_str_to_date(controle.deleted_at),
		)

	def model_to_entity(self, model: Controle) -> ControleEntity:
		return ControleEntity(
			id=model.id,
			navire_id=model.navire_id,
			date_controle=model.date_controle,
			statut=model.statut,
			motif=model.motif,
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