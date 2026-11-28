from werkzeug.exceptions import NotFound

from .abstraction import IMasseSalarialeRepository, IMasseSalarialeService
from .entity import MasseSalarialeEntity


class MasseSalarialeService(IMasseSalarialeService):
	def __init__(
			self, 
			repository: IMasseSalarialeRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		masse_salariale = self.repository.get_by_id(id)
		if masse_salariale is None: raise NotFound('masse_salariale not found')
		return masse_salariale
		
	def save(self, validated: MasseSalarialeEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: MasseSalarialeEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, masse_salariale=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)