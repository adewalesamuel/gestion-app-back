import dateutil
from datetime import datetime

from ....models.gu.validatorstep import ValidatorStep
from .abstraction import IValidatorStepFactory
from .entity import ValidatorStepEntity

class ValidatorStepFactory(IValidatorStepFactory):
	def __int__(self):
		pass

	def entity_to_model(self, validatorstep: ValidatorStepEntity) -> ValidatorStep:
		return ValidatorStep(
			id=validatorstep.id,
			demandestep_id=validatorstep.demandestep_id,
			profile=validatorstep.profile,
			status=validatorstep.status,
			comment=validatorstep.comment,
			validation=validatorstep.validation,
			created_at=self.parse_str_to_date(validatorstep.created_at),
			updated_at=self.parse_str_to_date(validatorstep.updated_at),
			deleted_at=self.parse_str_to_date(validatorstep.deleted_at),
		)

	def model_to_entity(self, model: ValidatorStep) -> ValidatorStepEntity:
		return ValidatorStepEntity(
			id=model.id,
			demandestep_id=model.demandestep_id,
			profile=model.profile,
			status=model.status,
			comment=model.comment,
			validation=model.validation,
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