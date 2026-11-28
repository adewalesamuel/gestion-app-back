from werkzeug.exceptions import NotFound

from .abstraction import IPersonneMoraleRepository, IPersonneMoraleService
from .entity import PersonneMoraleEntity


class PersonneMoraleService(IPersonneMoraleService):
	def __init__(
			self, 
			repository: IPersonneMoraleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		personne_morale = self.repository.get_by_id(id)
		if personne_morale is None: raise NotFound('personne_morale not found')
		return personne_morale
		
	def save(self, validated: PersonneMoraleEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PersonneMoraleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, personne_morale=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)