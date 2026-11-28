import dateutil
from datetime import datetime

from ....models.rc.contact import Contact
from .abstraction import IContactFactory
from .entity import ContactEntity

class ContactFactory(IContactFactory):
	def __int__(self):
		pass

	def entity_to_model(self, contact: ContactEntity) -> Contact:
		return Contact(
			id=contact.id,
			type=contact.type,
			valeur=contact.valeur,
			principal=contact.principal,
			created_at=self.parse_str_to_date(contact.created_at),
			updated_at=self.parse_str_to_date(contact.updated_at),
			deleted_at=self.parse_str_to_date(contact.deleted_at),
		)

	def model_to_entity(self, model: Contact) -> ContactEntity:
		return ContactEntity(
			id=model.id,
			type=model.type,
			valeur=model.valeur,
			principal=model.principal,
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