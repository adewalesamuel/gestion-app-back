import dateutil
from datetime import datetime

from ...models.representant import Representant
from .abstraction import IRepresentantFactory
from .entity import RepresentantEntity

class RepresentantFactory(IRepresentantFactory):
	def __int__(self):
		pass

	def entity_to_model(self, representant: RepresentantEntity) -> Representant:
		return Representant(
			id=representant.id,
			representant_id=representant.representant_id,
			fonction=representant.fonction,
			created_at=self.parse_str_to_date(representant.created_at),
			updated_at=self.parse_str_to_date(representant.updated_at),
			deleted_at=self.parse_str_to_date(representant.deleted_at),
		)

	def model_to_entity(self, model: Representant) -> RepresentantEntity:
		return RepresentantEntity(
			id=model.id,
			representant_id=model.representant_id,
			fonction=model.fonction,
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