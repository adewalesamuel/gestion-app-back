from typing import Any

from ....schemas.re.payment_type import PaymentTypeSchema
from .abstraction import IPaymentTypeValidator
from .entity import PaymentTypeEntity

class PaymentTypeValidator(IPaymentTypeValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PaymentTypeSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PaymentTypeEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		payment_type = PaymentTypeEntity(
			id=None,
			code=data_to_dict.get('code', None),
			label=data_to_dict.get('label', None),
			description=data_to_dict.get('description', None),
			logoUrl=data_to_dict.get('logoUrl', None),
			active=data_to_dict.get('active', None),
			displayOrder=data_to_dict.get('displayOrder', None),
			deleted=data_to_dict.get('deleted', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return payment_type