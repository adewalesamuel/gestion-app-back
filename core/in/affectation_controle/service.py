from werkzeug.exceptions import NotFound

from .abstraction import IAffectationControleRepository, IAffectationControleService
from .entity import AffectationControleEntity


class AffectationControleService(IAffectationControleService):
	def __init__(
			self, 
			repository: IAffectationControleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		affectation_controle = self.repository.get_by_id(id)
		if affectation_controle is None: raise NotFound('affectation_controle not found')
		return affectation_controle
		
	def save(self, validated: AffectationControleEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AffectationControleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, affectation_controle=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)