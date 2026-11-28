from werkzeug.exceptions import NotFound

from .abstraction import IControleRepository, IControleService
from .entity import ControleEntity


class ControleService(IControleService):
	def __init__(
			self, 
			repository: IControleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		controle = self.repository.get_by_id(id)
		if controle is None: raise NotFound('controle not found')
		return controle
		
	def save(self, validated: ControleEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ControleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, controle=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)