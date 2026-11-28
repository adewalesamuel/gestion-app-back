from werkzeug.exceptions import NotFound

from .abstraction import IPropulsionRepository, IPropulsionService
from .entity import PropulsionEntity


class PropulsionService(IPropulsionService):
	def __init__(
			self, 
			repository: IPropulsionRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		propulsion = self.repository.get_by_id(id)
		if propulsion is None: raise NotFound('propulsion not found')
		return propulsion
		
	def save(self, validated: PropulsionEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PropulsionEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, propulsion=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)