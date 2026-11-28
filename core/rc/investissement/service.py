from werkzeug.exceptions import NotFound

from .abstraction import IInvestissementRepository, IInvestissementService
from .entity import InvestissementEntity


class InvestissementService(IInvestissementService):
	def __init__(
			self, 
			repository: IInvestissementRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		investissement = self.repository.get_by_id(id)
		if investissement is None: raise NotFound('investissement not found')
		return investissement
		
	def save(self, validated: InvestissementEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: InvestissementEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, investissement=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)