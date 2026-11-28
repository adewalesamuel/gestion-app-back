from werkzeug.exceptions import NotFound

from .abstraction import IExamenRepository, IExamenService
from .entity import ExamenEntity


class ExamenService(IExamenService):
	def __init__(
			self, 
			repository: IExamenRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		examen = self.repository.get_by_id(id)
		if examen is None: raise NotFound('examen not found')
		return examen
		
	def save(self, validated: ExamenEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ExamenEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, examen=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)