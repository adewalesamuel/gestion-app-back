import dateutil
from datetime import datetime

from ....models.um.user import User
from .abstraction import IUserFactory
from .entity import UserEntity

class UserFactory(IUserFactory):
	def __int__(self):
		pass

	def entity_to_model(self, user: UserEntity) -> User:
		return User(
			id=user.id,
			username=user.username,
			full_name=user.full_name,
			email=user.email,
			passowrd=user.passowrd,
			status=user.status,
			metadata_=user.metadata_,
			created_at=self.parse_str_to_date(user.created_at),
			updated_at=self.parse_str_to_date(user.updated_at),
			deleted_at=self.parse_str_to_date(user.deleted_at),
		)

	def model_to_entity(self, model: User) -> UserEntity:
		return UserEntity(
			id=model.id,
			username=model.username,
			full_name=model.full_name,
			email=model.email,
			passowrd=model.passowrd,
			status=model.status,
			metadata_=model.metadata_,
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