from typing import Any, List

from ....schemas.um.authority import AuthoritySchema
from .abstraction import IAuthorityFactory, IAuthoritySerializer
from .entity import AuthorityEntity

class AuthoritySerializer(IAuthoritySerializer):
	def __init__(self, factory: IAuthorityFactory):
		self.schema = AuthoritySchema
		self.factory = factory

	def serialize(self, authority: AuthorityEntity):
		model = self.factory.entity_to_model(authority)
		return self.schema().dump(model)

	def serialize_many(
		self, authoritys: List[AuthorityEntity]
	) -> Any:
		model_list = map(
			lambda authority: self.factory.entity_to_model(authority),
			authoritys
		)
		return self.schema(many=True).dump(list(model_list))