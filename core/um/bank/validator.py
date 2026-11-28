from typing import Any

from ....schemas.um.bank import BankSchema
from .abstraction import IBankValidator
from .entity import BankEntity

class BankValidator(IBankValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = BankSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> BankEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		bank = BankEntity(
			id=None,
			company_info_id=data_to_dict.get('company_info_id', None),
			name=data_to_dict.get('name', None),
			rib=data_to_dict.get('rib', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return bank