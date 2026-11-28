from werkzeug.exceptions import NotFound

from .abstraction import IRapportVisiteRepository, IRapportVisiteService
from .entity import RapportVisiteEntity


class RapportVisiteService(IRapportVisiteService):
	def __init__(
			self, 
			repository: IRapportVisiteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		rapport_visite = self.repository.get_by_id(id)
		if rapport_visite is None: raise NotFound('rapport_visite not found')
		return rapport_visite
		
	def save(self, validated: RapportVisiteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: RapportVisiteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, rapport_visite=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)