from werkzeug.exceptions import NotFound

from .abstraction import IPersonneRepository, IPersonneService
from .entity import PersonneEntity


class PersonneService(IPersonneService):
	def __init__(
			self, 
			repository: IPersonneRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		personne = self.repository.get_by_id(id)
		if personne is None: raise NotFound('personne not found')
		return personne
		
	def save(self, validated: PersonneEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PersonneEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, personne=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)