from werkzeug.exceptions import NotFound

from .abstraction import IEleveRepository, IEleveService
from .entity import EleveEntity


class EleveService(IEleveService):
	def __init__(
			self, 
			repository: IEleveRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		eleve = self.repository.get_by_id(id)
		if eleve is None: raise NotFound('eleve not found')
		return eleve
		
	def save(self, validated: EleveEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: EleveEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, eleve=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)