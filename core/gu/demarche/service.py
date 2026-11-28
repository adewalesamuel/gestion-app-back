from werkzeug.exceptions import NotFound

from .abstraction import IDemarcheRepository, IDemarcheService
from .entity import DemarcheEntity


class DemarcheService(IDemarcheService):
	def __init__(
			self, 
			repository: IDemarcheRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		demarche = self.repository.get_by_id(id)
		if demarche is None: raise NotFound('demarche not found')
		return demarche
		
	def save(self, validated: DemarcheEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DemarcheEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, demarche=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)