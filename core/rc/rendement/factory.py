import dateutil
from datetime import datetime

from ....models.rc.rendement import Rendement
from .abstraction import IRendementFactory
from .entity import RendementEntity

class RendementFactory(IRendementFactory):
	def __int__(self):
		pass

	def entity_to_model(self, rendement: RendementEntity) -> Rendement:
		return Rendement(
			id=rendement.id,
			annee=rendement.annee,
			tonnageManutentionne=rendement.tonnageManutentionne,
			nombreNaviresConsignes=rendement.nombreNaviresConsignes,
			created_at=self.parse_str_to_date(rendement.created_at),
			updated_at=self.parse_str_to_date(rendement.updated_at),
			deleted_at=self.parse_str_to_date(rendement.deleted_at),
		)

	def model_to_entity(self, model: Rendement) -> RendementEntity:
		return RendementEntity(
			id=model.id,
			annee=model.annee,
			tonnageManutentionne=model.tonnageManutentionne,
			nombreNaviresConsignes=model.nombreNaviresConsignes,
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