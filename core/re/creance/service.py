from werkzeug.exceptions import NotFound

from .abstraction import ICreanceRepository, ICreanceService
from .entity import CreanceEntity


class CreanceService(ICreanceService):
	def __init__(
			self, 
			repository: ICreanceRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		creance = self.repository.get_by_id(id)
		if creance is None: raise NotFound('creance not found')
		return creance
		
	def save(self, validated: CreanceEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CreanceEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, creance=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)