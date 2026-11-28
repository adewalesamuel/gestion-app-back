import dateutil
from datetime import datetime

from ....models.gu.config_assignation import ConfigAssignation
from .abstraction import IConfigAssignationFactory
from .entity import ConfigAssignationEntity

class ConfigAssignationFactory(IConfigAssignationFactory):
	def __int__(self):
		pass

	def entity_to_model(self, config_assignation: ConfigAssignationEntity) -> ConfigAssignation:
		return ConfigAssignation(
			id=config_assignation.id,
			step_id=config_assignation.step_id,
			profile_id=config_assignation.profile_id,
			required=config_assignation.required,
			created_at=self.parse_str_to_date(config_assignation.created_at),
			updated_at=self.parse_str_to_date(config_assignation.updated_at),
			deleted_at=self.parse_str_to_date(config_assignation.deleted_at),
		)

	def model_to_entity(self, model: ConfigAssignation) -> ConfigAssignationEntity:
		return ConfigAssignationEntity(
			id=model.id,
			step_id=model.step_id,
			profile_id=model.profile_id,
			required=model.required,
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