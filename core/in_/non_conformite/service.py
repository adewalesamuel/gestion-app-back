from werkzeug.exceptions import NotFound

from .abstraction import INonConformiteRepository, INonConformiteService
from .entity import NonConformiteEntity


class NonConformiteService(INonConformiteService):
	def __init__(
			self, 
			repository: INonConformiteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		non_conformite = self.repository.get_by_id(id)
		if non_conformite is None: raise NotFound('non_conformite not found')
		return non_conformite
		
	def save(self, validated: NonConformiteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: NonConformiteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, non_conformite=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)