from werkzeug.exceptions import NotFound

from .abstraction import IActifRepository, IActifService
from .entity import ActifEntity


class ActifService(IActifService):
	def __init__(
			self, 
			repository: IActifRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		actif = self.repository.get_by_id(id)
		if actif is None: raise NotFound('actif not found')
		return actif
		
	def save(self, validated: ActifEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ActifEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, actif=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)