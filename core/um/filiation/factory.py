import dateutil
from datetime import datetime

from ....models.um.filiation import Filiation
from .abstraction import IFiliationFactory
from .entity import FiliationEntity

class FiliationFactory(IFiliationFactory):
	def __int__(self):
		pass

	def entity_to_model(self, filiation: FiliationEntity) -> Filiation:
		return Filiation(
			id=filiation.id,
			profile_id=filiation.profile_id,
			fullname=filiation.fullname,
			parent=filiation.parent,
			created_at=self.parse_str_to_date(filiation.created_at),
			updated_at=self.parse_str_to_date(filiation.updated_at),
			deleted_at=self.parse_str_to_date(filiation.deleted_at),
		)

	def model_to_entity(self, model: Filiation) -> FiliationEntity:
		return FiliationEntity(
			id=model.id,
			profile_id=model.profile_id,
			fullname=model.fullname,
			parent=model.parent,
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