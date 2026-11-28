from typing import Any

from ....schemas.gu.step import StepSchema
from .abstraction import IStepValidator
from .entity import StepEntity

class StepValidator(IStepValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = StepSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> StepEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		step = StepEntity(
			id=None,
			name=data_to_dict.get('name', None),
			position=data_to_dict.get('position', None),
			step_id=data_to_dict.get('step_id', None),
			workflow_id=data_to_dict.get('workflow_id', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return step