from typing import Any

from ....schemas.um.profile import ProfileSchema
from .abstraction import IProfileValidator
from .entity import ProfileEntity

class ProfileValidator(IProfileValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ProfileSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ProfileEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		profile = ProfileEntity(
			id=None,
			user_id=data_to_dict.get('user_id', None),
			lastname=data_to_dict.get('lastname', None),
			firstname=data_to_dict.get('firstname', None),
			birthdate=data_to_dict.get('birthdate', None),
			email=data_to_dict.get('email', None),
			nationality=data_to_dict.get('nationality', None),
			activity=data_to_dict.get('activity', None),
			country=data_to_dict.get('country', None),
			city=data_to_dict.get('city', None),
			town=data_to_dict.get('town', None),
			street=data_to_dict.get('street', None),
			district=data_to_dict.get('district', None),
			building=data_to_dict.get('building', None),
			floor=data_to_dict.get('floor', None),
			door=data_to_dict.get('door', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return profile