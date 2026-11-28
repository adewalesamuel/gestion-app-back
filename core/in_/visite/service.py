from werkzeug.exceptions import NotFound

from .abstraction import IVisiteRepository, IVisiteService
from .entity import VisiteEntity


class VisiteService(IVisiteService):
	def __init__(
			self, 
			repository: IVisiteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		visite = self.repository.get_by_id(id)
		if visite is None: raise NotFound('visite not found')
		return visite
		
	def save(self, validated: VisiteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: VisiteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, visite=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)