import dateutil
from datetime import datetime

from ....models.um.contact import UM_Contact
from .abstraction import IContactFactory
from .entity import ContactEntity

class ContactFactory(IContactFactory):
	def __int__(self):
		pass

	def entity_to_model(self, contact: ContactEntity) -> UM_Contact:
		return Contact(
			id=contact.id,
			profile_id=contact.profile_id,
			company_info_id=contact.company_info_id,
			type=contact.type,
			valeur=contact.valeur,
			created_at=self.parse_str_to_date(contact.created_at),
			updated_at=self.parse_str_to_date(contact.updated_at),
			deleted_at=self.parse_str_to_date(contact.deleted_at),
		)

	def model_to_entity(self, model: UM_Contact) -> ContactEntity:
		return ContactEntity(
			id=model.id,
			profile_id=model.profile_id,
			company_info_id=model.company_info_id,
			type=model.type,
			valeur=model.valeur,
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