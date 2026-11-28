from typing import Any

from ...schemas.classification import ClassificationSchema
from .abstraction import IClassificationValidator
from .entity import ClassificationEntity

class ClassificationValidator(IClassificationValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ClassificationSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ClassificationEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		classification = ClassificationEntity(
			id=None,
			classification_id=data_to_dict.get('classification_id', None),
			code=data_to_dict.get('code', None),
			libelle=data_to_dict.get('libelle', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return classification