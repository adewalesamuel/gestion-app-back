from typing import Any

from ....schemas.re.payment_type_field import PaymentTypeFieldSchema
from .abstraction import IPaymentTypeFieldValidator
from .entity import PaymentTypeFieldEntity

class PaymentTypeFieldValidator(IPaymentTypeFieldValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PaymentTypeFieldSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PaymentTypeFieldEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		payment_type_field = PaymentTypeFieldEntity(
			id=None,
			payment_type_id=data_to_dict.get('payment_type_id', None),
			fieldName=data_to_dict.get('fieldName', None),
			fieldLabel=data_to_dict.get('fieldLabel', None),
			fieldType=data_to_dict.get('fieldType', None),
			required=data_to_dict.get('required', None),
			displayOrder=data_to_dict.get('displayOrder', None),
			placeholder=data_to_dict.get('placeholder', None),
			logoUrl=data_to_dict.get('logoUrl', None),
			deleted=data_to_dict.get('deleted', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return payment_type_field