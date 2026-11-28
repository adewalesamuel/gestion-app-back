from werkzeug.exceptions import NotFound

from .abstraction import IPersonnePhysiqueRepository, IPersonnePhysiqueService
from .entity import PersonnePhysiqueEntity


class PersonnePhysiqueService(IPersonnePhysiqueService):
	def __init__(
			self, 
			repository: IPersonnePhysiqueRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		personne_physique = self.repository.get_by_id(id)
		if personne_physique is None: raise NotFound('personne_physique not found')
		return personne_physique
		
	def save(self, validated: PersonnePhysiqueEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PersonnePhysiqueEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, personne_physique=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)