from werkzeug.exceptions import NotFound

from .abstraction import IFiliationRepository, IFiliationService
from .entity import FiliationEntity


class FiliationService(IFiliationService):
	def __init__(
			self, 
			repository: IFiliationRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		filiation = self.repository.get_by_id(id)
		if filiation is None: raise NotFound('filiation not found')
		return filiation
		
	def save(self, validated: FiliationEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: FiliationEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, filiation=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)