from typing import Any, List

from ....schemas.um.profile import ProfileSchema
from .abstraction import IProfileFactory, IProfileSerializer
from .entity import ProfileEntity

class ProfileSerializer(IProfileSerializer):
	def __init__(self, factory: IProfileFactory):
		self.schema = ProfileSchema
		self.factory = factory

	def serialize(self, profile: ProfileEntity):
		model = self.factory.entity_to_model(profile)
		return self.schema().dump(model)

	def serialize_many(
		self, profiles: List[ProfileEntity]
	) -> Any:
		model_list = map(
			lambda profile: self.factory.entity_to_model(profile),
			profiles
		)
		return self.schema(many=True).dump(list(model_list))