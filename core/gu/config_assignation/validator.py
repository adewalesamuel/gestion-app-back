from typing import Any

from ....schemas.gu.config_assignation import ConfigAssignationSchema
from .abstraction import IConfigAssignationValidator
from .entity import ConfigAssignationEntity

class ConfigAssignationValidator(IConfigAssignationValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ConfigAssignationSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ConfigAssignationEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		config_assignation = ConfigAssignationEntity(
			id=None,
			step_id=data_to_dict.get('step_id', None),
			profile_id=data_to_dict.get('profile_id', None),
			required=data_to_dict.get('required', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return config_assignation