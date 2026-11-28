from typing import Any

from ....schemas.re.payment import PaymentSchema
from .abstraction import IPaymentValidator
from .entity import PaymentEntity

class PaymentValidator(IPaymentValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PaymentSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PaymentEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		payment = PaymentEntity(
			id=None,
			referenceId=data_to_dict.get('referenceId', None),
			amount=data_to_dict.get('amount', None),
			sourceType=data_to_dict.get('sourceType', None),
			paymentMethod=data_to_dict.get('paymentMethod', None),
			comment=data_to_dict.get('comment', None),
			extraFields=data_to_dict.get('extraFields', None),
			status=data_to_dict.get('status', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return payment