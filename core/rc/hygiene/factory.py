import dateutil
from datetime import datetime

from ....models.rc.hygiene import Hygiene
from .abstraction import IHygieneFactory
from .entity import HygieneEntity

class HygieneFactory(IHygieneFactory):
	def __int__(self):
		pass

	def entity_to_model(self, hygiene: HygieneEntity) -> Hygiene:
		return Hygiene(
			id=hygiene.id,
			nombreToilettes=hygiene.nombreToilettes,
			systemeEauPotable=hygiene.systemeEauPotable,
			capaciteReservoirEau=hygiene.capaciteReservoirEau,
			systemeEauxUsees=hygiene.systemeEauxUsees,
			systemeVentilation=hygiene.systemeVentilation,
			created_at=self.parse_str_to_date(hygiene.created_at),
			updated_at=self.parse_str_to_date(hygiene.updated_at),
			deleted_at=self.parse_str_to_date(hygiene.deleted_at),
		)

	def model_to_entity(self, model: Hygiene) -> HygieneEntity:
		return HygieneEntity(
			id=model.id,
			nombreToilettes=model.nombreToilettes,
			systemeEauPotable=model.systemeEauPotable,
			capaciteReservoirEau=model.capaciteReservoirEau,
			systemeEauxUsees=model.systemeEauxUsees,
			systemeVentilation=model.systemeVentilation,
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