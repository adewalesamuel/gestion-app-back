import dateutil
from datetime import datetime

from ....models.in_.navire import Navire
from .abstraction import INavireFactory
from .entity import NavireEntity

class NavireFactory(INavireFactory):
	def __int__(self):
		pass

	def entity_to_model(self, navire: NavireEntity) -> Navire:
		return Navire(
			id=navire.id,
			client_id=navire.client_id,
			nom=navire.nom,
			pavilion=navire.pavilion,
			type=navire.type,
			imo=navire.imo,
			created_at=self.parse_str_to_date(navire.created_at),
			updated_at=self.parse_str_to_date(navire.updated_at),
			deleted_at=self.parse_str_to_date(navire.deleted_at),
		)

	def model_to_entity(self, model: Navire) -> NavireEntity:
		return NavireEntity(
			id=model.id,
			client_id=model.client_id,
			nom=model.nom,
			pavilion=model.pavilion,
			type=model.type,
			imo=model.imo,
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