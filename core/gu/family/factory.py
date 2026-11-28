import dateutil
from datetime import datetime

from ....models.gu.family import Family
from .abstraction import IFamilyFactory
from .entity import FamilyEntity

class FamilyFactory(IFamilyFactory):
	def __int__(self):
		pass

	def entity_to_model(self, family: FamilyEntity) -> Family:
		return Family(
			id=family.id,
			family_id=family.family_id,
			title=family.title,
			description=family.description,
			price=family.price,
			code=family.code,
			createdby=family.createdby,
			updatedby=family.updatedby,
			created_at=self.parse_str_to_date(family.created_at),
			updated_at=self.parse_str_to_date(family.updated_at),
			deleted_at=self.parse_str_to_date(family.deleted_at),
		)

	def model_to_entity(self, model: Family) -> FamilyEntity:
		return FamilyEntity(
			id=model.id,
			family_id=model.family_id,
			title=model.title,
			description=model.description,
			price=model.price,
			code=model.code,
			createdby=model.createdby,
			updatedby=model.updatedby,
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