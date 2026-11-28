import dateutil
from datetime import datetime

from ....models.um.authority import Authority
from .abstraction import IAuthorityFactory
from .entity import AuthorityEntity

class AuthorityFactory(IAuthorityFactory):
	def __int__(self):
		pass

	def entity_to_model(self, authority: AuthorityEntity) -> Authority:
		return Authority(
			id=authority.id,
			user_id=authority.user_id,
			name=authority.name,
			description=authority.description,
			permissions=authority.permissions,
			created_at=self.parse_str_to_date(authority.created_at),
			updated_at=self.parse_str_to_date(authority.updated_at),
			deleted_at=self.parse_str_to_date(authority.deleted_at),
		)

	def model_to_entity(self, model: Authority) -> AuthorityEntity:
		return AuthorityEntity(
			id=model.id,
			user_id=model.user_id,
			name=model.name,
			description=model.description,
			permissions=model.permissions,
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