from werkzeug.exceptions import NotFound

from .abstraction import IPaymentRepository, IPaymentService
from .entity import PaymentEntity


class PaymentService(IPaymentService):
	def __init__(
			self, 
			repository: IPaymentRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		payment = self.repository.get_by_id(id)
		if payment is None: raise NotFound('payment not found')
		return payment
		
	def save(self, validated: PaymentEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PaymentEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, payment=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)