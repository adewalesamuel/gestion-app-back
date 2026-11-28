from werkzeug.exceptions import NotFound

from .abstraction import IEnginRepository, IEnginService
from .entity import EnginEntity


class EnginService(IEnginService):
	def __init__(
			self, 
			repository: IEnginRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		engin = self.repository.get_by_id(id)
		if engin is None: raise NotFound('engin not found')
		return engin
		
	def save(self, validated: EnginEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: EnginEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, engin=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)