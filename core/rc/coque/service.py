from werkzeug.exceptions import NotFound

from .abstraction import ICoqueRepository, ICoqueService
from .entity import CoqueEntity


class CoqueService(ICoqueService):
	def __init__(
			self, 
			repository: ICoqueRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		coque = self.repository.get_by_id(id)
		if coque is None: raise NotFound('coque not found')
		return coque
		
	def save(self, validated: CoqueEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CoqueEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, coque=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)