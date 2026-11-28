import dateutil
from datetime import datetime

from ....models.um.bank import Bank
from .abstraction import IBankFactory
from .entity import BankEntity

class BankFactory(IBankFactory):
	def __int__(self):
		pass

	def entity_to_model(self, bank: BankEntity) -> Bank:
		return Bank(
			id=bank.id,
			company_info_id=bank.company_info_id,
			name=bank.name,
			rib=bank.rib,
			created_at=self.parse_str_to_date(bank.created_at),
			updated_at=self.parse_str_to_date(bank.updated_at),
			deleted_at=self.parse_str_to_date(bank.deleted_at),
		)

	def model_to_entity(self, model: Bank) -> BankEntity:
		return BankEntity(
			id=model.id,
			company_info_id=model.company_info_id,
			name=model.name,
			rib=model.rib,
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