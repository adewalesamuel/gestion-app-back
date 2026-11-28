import dateutil
from datetime import datetime

from ...models.classification import Classification
from .abstraction import IClassificationFactory
from .entity import ClassificationEntity

class ClassificationFactory(IClassificationFactory):
	def __int__(self):
		pass

	def entity_to_model(self, classification: ClassificationEntity) -> Classification:
		return Classification(
			id=classification.id,
			classification_id=classification.classification_id,
			code=classification.code,
			libelle=classification.libelle,
			created_at=self.parse_str_to_date(classification.created_at),
			updated_at=self.parse_str_to_date(classification.updated_at),
			deleted_at=self.parse_str_to_date(classification.deleted_at),
		)

	def model_to_entity(self, model: Classification) -> ClassificationEntity:
		return ClassificationEntity(
			id=model.id,
			classification_id=model.classification_id,
			code=model.code,
			libelle=model.libelle,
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