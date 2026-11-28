from werkzeug.exceptions import NotFound

from .abstraction import ICaracteristiquesRepository, ICaracteristiquesService
from .entity import CaracteristiquesEntity


class CaracteristiquesService(ICaracteristiquesService):
	def __init__(
			self, 
			repository: ICaracteristiquesRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		caracteristiques = self.repository.get_by_id(id)
		if caracteristiques is None: raise NotFound('caracteristiques not found')
		return caracteristiques
		
	def save(self, validated: CaracteristiquesEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CaracteristiquesEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, caracteristiques=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)