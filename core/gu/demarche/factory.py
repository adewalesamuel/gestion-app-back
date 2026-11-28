import dateutil
from datetime import datetime

from ...models.demarche import Demarche
from .abstraction import IDemarcheFactory
from .entity import DemarcheEntity

class DemarcheFactory(IDemarcheFactory):
	def __int__(self):
		pass

	def entity_to_model(self, demarche: DemarcheEntity) -> Demarche:
		return Demarche(
			id=demarche.id,
			family_id=demarche.family_id,
			parentDemarche_id=demarche.parentDemarche_id,
			code=demarche.code,
			title=demarche.title,
			price=demarche.price,
			description=demarche.description,
			fileform=demarche.fileform,
			created_at=self.parse_str_to_date(demarche.created_at),
			updated_at=self.parse_str_to_date(demarche.updated_at),
			deleted_at=self.parse_str_to_date(demarche.deleted_at),
		)

	def model_to_entity(self, model: Demarche) -> DemarcheEntity:
		return DemarcheEntity(
			id=model.id,
			family_id=model.family_id,
			parentDemarche_id=model.parentDemarche_id,
			code=model.code,
			title=model.title,
			price=model.price,
			description=model.description,
			fileform=model.fileform,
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