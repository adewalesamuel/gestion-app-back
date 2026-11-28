from werkzeug.exceptions import NotFound

from .abstraction import IAffectationExamenRepository, IAffectationExamenService
from .entity import AffectationExamenEntity


class AffectationExamenService(IAffectationExamenService):
	def __init__(
			self, 
			repository: IAffectationExamenRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		affectation_examen = self.repository.get_by_id(id)
		if affectation_examen is None: raise NotFound('affectation_examen not found')
		return affectation_examen
		
	def save(self, validated: AffectationExamenEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AffectationExamenEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, affectation_examen=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)