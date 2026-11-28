from typing import Any, List

from ....schemas.um.user import UserSchema
from .abstraction import IUserFactory, IUserSerializer
from .entity import UserEntity

class UserSerializer(IUserSerializer):
	def __init__(self, factory: IUserFactory):
		self.schema = UserSchema
		self.factory = factory

	def serialize(self, user: UserEntity):
		model = self.factory.entity_to_model(user)
		return self.schema().dump(model)

	def serialize_many(
		self, users: List[UserEntity]
	) -> Any:
		model_list = map(
			lambda user: self.factory.entity_to_model(user),
			users
		)
		return self.schema(many=True).dump(list(model_list))