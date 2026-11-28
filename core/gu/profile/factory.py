import dateutil
from datetime import datetime

from ...models.profile import Profile
from .abstraction import IProfileFactory
from .entity import ProfileEntity

class ProfileFactory(IProfileFactory):
	def __int__(self):
		pass

	def entity_to_model(self, profile: ProfileEntity) -> Profile:
		return Profile(
			id=profile.id,
			profile_id=profile.profile_id,
			role=profile.role,
			description=profile.description,
			created_at=self.parse_str_to_date(profile.created_at),
			updated_at=self.parse_str_to_date(profile.updated_at),
			deleted_at=self.parse_str_to_date(profile.deleted_at),
		)

	def model_to_entity(self, model: Profile) -> ProfileEntity:
		return ProfileEntity(
			id=model.id,
			profile_id=model.profile_id,
			role=model.role,
			description=model.description,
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