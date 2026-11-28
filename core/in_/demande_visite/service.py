from werkzeug.exceptions import NotFound

from .abstraction import IDemandeVisiteRepository, IDemandeVisiteService
from .entity import DemandeVisiteEntity


class DemandeVisiteService(IDemandeVisiteService):
	def __init__(
			self, 
			repository: IDemandeVisiteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		demande_visite = self.repository.get_by_id(id)
		if demande_visite is None: raise NotFound('demande_visite not found')
		return demande_visite
		
	def save(self, validated: DemandeVisiteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DemandeVisiteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, demande_visite=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)