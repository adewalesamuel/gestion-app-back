from typing import Any

from ....schemas.in_.navire import NavireSchema
from .abstraction import INavireValidator
from .entity import NavireEntity

class NavireValidator(INavireValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = NavireSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> NavireEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		navire = NavireEntity(
			id=None,
			client_id=data_to_dict.get('client_id', None),
			nom=data_to_dict.get('nom', None),
			pavilion=data_to_dict.get('pavilion', None),
			type=data_to_dict.get('type', None),
			imo=data_to_dict.get('imo', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return navire