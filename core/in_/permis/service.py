from werkzeug.exceptions import NotFound

from .abstraction import IPermisRepository, IPermisService
from .entity import PermisEntity


class PermisService(IPermisService):
	def __init__(
			self, 
			repository: IPermisRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		permis = self.repository.get_by_id(id)
		if permis is None: raise NotFound('permis not found')
		return permis
		
	def save(self, validated: PermisEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PermisEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, permis=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)