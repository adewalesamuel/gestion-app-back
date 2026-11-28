from werkzeug.exceptions import NotFound

from .abstraction import IAdresseRepository, IAdresseService
from .entity import AdresseEntity


class AdresseService(IAdresseService):
	def __init__(
			self, 
			repository: IAdresseRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		adresse = self.repository.get_by_id(id)
		if adresse is None: raise NotFound('adresse not found')
		return adresse
		
	def save(self, validated: AdresseEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AdresseEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, adresse=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)