from typing import Any

from ....schemas.in_.client import ClientSchema
from .abstraction import IClientValidator
from .entity import ClientEntity

class ClientValidator(IClientValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ClientSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ClientEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		client = ClientEntity(
			id=None,
			nom=data_to_dict.get('nom', None),
			type=data_to_dict.get('type', None),
			email=data_to_dict.get('email', None),
			telephone=data_to_dict.get('telephone', None),
			numero_agrement=data_to_dict.get('numero_agrement', None),
			adresse=data_to_dict.get('adresse', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return client