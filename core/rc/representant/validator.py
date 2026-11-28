from typing import Any

from ...schemas.representant import RepresentantSchema
from .abstraction import IRepresentantValidator
from .entity import RepresentantEntity

class RepresentantValidator(IRepresentantValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = RepresentantSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> RepresentantEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		representant = RepresentantEntity(
			id=None,
			representant_id=data_to_dict.get('representant_id', None),
			fonction=data_to_dict.get('fonction', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return representant