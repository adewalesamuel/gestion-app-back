from werkzeug.exceptions import NotFound

from .abstraction import IReclamationRepository, IReclamationService
from .entity import ReclamationEntity


class ReclamationService(IReclamationService):
	def __init__(
			self, 
			repository: IReclamationRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		reclamation = self.repository.get_by_id(id)
		if reclamation is None: raise NotFound('reclamation not found')
		return reclamation
		
	def save(self, validated: ReclamationEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ReclamationEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, reclamation=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)