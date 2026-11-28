from werkzeug.exceptions import NotFound

from .abstraction import IRendementRepository, IRendementService
from .entity import RendementEntity


class RendementService(IRendementService):
	def __init__(
			self, 
			repository: IRendementRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		rendement = self.repository.get_by_id(id)
		if rendement is None: raise NotFound('rendement not found')
		return rendement
		
	def save(self, validated: RendementEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: RendementEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, rendement=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)