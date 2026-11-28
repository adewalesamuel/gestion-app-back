from werkzeug.exceptions import NotFound

from .abstraction import IOrdreRecetteRepository, IOrdreRecetteService
from .entity import OrdreRecetteEntity


class OrdreRecetteService(IOrdreRecetteService):
	def __init__(
			self, 
			repository: IOrdreRecetteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		ordre_recette = self.repository.get_by_id(id)
		if ordre_recette is None: raise NotFound('ordre_recette not found')
		return ordre_recette
		
	def save(self, validated: OrdreRecetteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: OrdreRecetteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, ordre_recette=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)