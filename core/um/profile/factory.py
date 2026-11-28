import dateutil
from datetime import datetime

from ....models.um.profile import UM_Profile
from .abstraction import IProfileFactory
from .entity import ProfileEntity

class ProfileFactory(IProfileFactory):
	def __int__(self):
		pass

	def entity_to_model(self, profile: ProfileEntity) -> UM_Profile:
		return Profile(
			id=profile.id,
			user_id=profile.user_id,
			lastname=profile.lastname,
			firstname=profile.firstname,
			birthdate=profile.birthdate,
			email=profile.email,
			nationality=profile.nationality,
			activity=profile.activity,
			country=profile.country,
			city=profile.city,
			town=profile.town,
			street=profile.street,
			district=profile.district,
			building=profile.building,
			floor=profile.floor,
			door=profile.door,
			created_at=self.parse_str_to_date(profile.created_at),
			updated_at=self.parse_str_to_date(profile.updated_at),
			deleted_at=self.parse_str_to_date(profile.deleted_at),
		)

	def model_to_entity(self, model: UM_Profile) -> ProfileEntity:
		return ProfileEntity(
			id=model.id,
			user_id=model.user_id,
			lastname=model.lastname,
			firstname=model.firstname,
			birthdate=model.birthdate,
			email=model.email,
			nationality=model.nationality,
			activity=model.activity,
			country=model.country,
			city=model.city,
			town=model.town,
			street=model.street,
			district=model.district,
			building=model.building,
			floor=model.floor,
			door=model.door,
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