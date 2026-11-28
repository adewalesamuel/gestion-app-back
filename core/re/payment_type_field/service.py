from werkzeug.exceptions import NotFound

from .abstraction import IPaymentTypeFieldRepository, IPaymentTypeFieldService
from .entity import PaymentTypeFieldEntity


class PaymentTypeFieldService(IPaymentTypeFieldService):
	def __init__(
			self, 
			repository: IPaymentTypeFieldRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		payment_type_field = self.repository.get_by_id(id)
		if payment_type_field is None: raise NotFound('payment_type_field not found')
		return payment_type_field
		
	def save(self, validated: PaymentTypeFieldEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PaymentTypeFieldEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, payment_type_field=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)