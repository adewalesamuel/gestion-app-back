from werkzeug.exceptions import NotFound

from .abstraction import IRapportExamenRepository, IRapportExamenService
from .entity import RapportExamenEntity


class RapportExamenService(IRapportExamenService):
	def __init__(
			self, 
			repository: IRapportExamenRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		rapport_examen = self.repository.get_by_id(id)
		if rapport_examen is None: raise NotFound('rapport_examen not found')
		return rapport_examen
		
	def save(self, validated: RapportExamenEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: RapportExamenEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, rapport_examen=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)