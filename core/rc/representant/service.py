from werkzeug.exceptions import NotFound

from .abstraction import IRepresentantRepository, IRepresentantService
from .entity import RepresentantEntity


class RepresentantService(IRepresentantService):
	def __init__(
			self, 
			repository: IRepresentantRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		representant = self.repository.get_by_id(id)
		if representant is None: raise NotFound('representant not found')
		return representant
		
	def save(self, validated: RepresentantEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: RepresentantEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, representant=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)