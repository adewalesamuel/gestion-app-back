from werkzeug.exceptions import NotFound

from .abstraction import IDemandePermisRepository, IDemandePermisService
from .entity import DemandePermisEntity


class DemandePermisService(IDemandePermisService):
	def __init__(
			self, 
			repository: IDemandePermisRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		demande_permis = self.repository.get_by_id(id)
		if demande_permis is None: raise NotFound('demande_permis not found')
		return demande_permis
		
	def save(self, validated: DemandePermisEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DemandePermisEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, demande_permis=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)