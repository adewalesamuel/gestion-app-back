from werkzeug.exceptions import NotFound

from .abstraction import IBankRepository, IBankService
from .entity import BankEntity


class BankService(IBankService):
	def __init__(
			self, 
			repository: IBankRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		bank = self.repository.get_by_id(id)
		if bank is None: raise NotFound('bank not found')
		return bank
		
	def save(self, validated: BankEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: BankEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, bank=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)