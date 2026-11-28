from typing import Any, List

from ....schemas.rc.contact import ContactSchema
from .abstraction import IContactFactory, IContactSerializer
from .entity import ContactEntity

class ContactSerializer(IContactSerializer):
	def __init__(self, factory: IContactFactory):
		self.schema = ContactSchema
		self.factory = factory

	def serialize(self, contact: ContactEntity):
		model = self.factory.entity_to_model(contact)
		return self.schema().dump(model)

	def serialize_many(
		self, contacts: List[ContactEntity]
	) -> Any:
		model_list = map(
			lambda contact: self.factory.entity_to_model(contact),
			contacts
		)
		return self.schema(many=True).dump(list(model_list))