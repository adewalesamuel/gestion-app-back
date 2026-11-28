from werkzeug.exceptions import NotFound

from .abstraction import IRapportControleRepository, IRapportControleService
from .entity import RapportControleEntity


class RapportControleService(IRapportControleService):
	def __init__(
			self, 
			repository: IRapportControleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		rapport_controle = self.repository.get_by_id(id)
		if rapport_controle is None: raise NotFound('rapport_controle not found')
		return rapport_controle
		
	def save(self, validated: RapportControleEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: RapportControleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, rapport_controle=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)