from typing import Any

from ....schemas.gu.validatorstep import ValidatorStepSchema
from .abstraction import IValidatorStepValidator
from .entity import ValidatorStepEntity

class ValidatorStepValidator(IValidatorStepValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ValidatorStepSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ValidatorStepEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		validatorstep = ValidatorStepEntity(
			id=None,
			demandestep_id=data_to_dict.get('demandestep_id', None),
			profile=data_to_dict.get('profile', None),
			status=data_to_dict.get('status', None),
			comment=data_to_dict.get('comment', None),
			validation=data_to_dict.get('validation', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return validatorstep