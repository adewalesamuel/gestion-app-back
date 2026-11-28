from werkzeug.exceptions import NotFound

from .abstraction import IPaymentTypeRepository, IPaymentTypeService
from .entity import PaymentTypeEntity


class PaymentTypeService(IPaymentTypeService):
	def __init__(
			self, 
			repository: IPaymentTypeRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		payment_type = self.repository.get_by_id(id)
		if payment_type is None: raise NotFound('payment_type not found')
		return payment_type
		
	def save(self, validated: PaymentTypeEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PaymentTypeEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, payment_type=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)