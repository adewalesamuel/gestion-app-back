import dateutil
from datetime import datetime

from ....models.gu.step import Step
from .abstraction import IStepFactory
from .entity import StepEntity

class StepFactory(IStepFactory):
	def __int__(self):
		pass

	def entity_to_model(self, step: StepEntity) -> Step:
		return Step(
			id=step.id,
			name=step.name,
			position=step.position,
			step_id=step.step_id,
			workflow_id=step.workflow_id,
			created_at=self.parse_str_to_date(step.created_at),
			updated_at=self.parse_str_to_date(step.updated_at),
			deleted_at=self.parse_str_to_date(step.deleted_at),
		)

	def model_to_entity(self, model: Step) -> StepEntity:
		return StepEntity(
			id=model.id,
			name=model.name,
			position=model.position,
			step_id=model.step_id,
			workflow_id=model.workflow_id,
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