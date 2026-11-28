from typing import Any

from ....schemas.um.filiation import FiliationSchema
from .abstraction import IFiliationValidator
from .entity import FiliationEntity

class FiliationValidator(IFiliationValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = FiliationSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> FiliationEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		filiation = FiliationEntity(
			id=None,
			profile_id=data_to_dict.get('profile_id', None),
			fullname=data_to_dict.get('fullname', None),
			parent=data_to_dict.get('parent', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return filiation