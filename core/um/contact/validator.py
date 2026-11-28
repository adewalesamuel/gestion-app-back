from typing import Any

from ....schemas.um.contact import ContactSchema
from .abstraction import IContactValidator
from .entity import ContactEntity

class ContactValidator(IContactValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ContactSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ContactEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		contact = ContactEntity(
			id=None,
			profile_id=data_to_dict.get('profile_id', None),
			company_info_id=data_to_dict.get('company_info_id', None),
			type=data_to_dict.get('type', None),
			valeur=data_to_dict.get('valeur', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return contact