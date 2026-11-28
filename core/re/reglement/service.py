from werkzeug.exceptions import NotFound

from .abstraction import IReglementRepository, IReglementService
from .entity import ReglementEntity


class ReglementService(IReglementService):
	def __init__(
			self, 
			repository: IReglementRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		reglement = self.repository.get_by_id(id)
		if reglement is None: raise NotFound('reglement not found')
		return reglement
		
	def save(self, validated: ReglementEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ReglementEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, reglement=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)