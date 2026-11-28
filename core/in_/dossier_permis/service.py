from werkzeug.exceptions import NotFound

from .abstraction import IDossierPermisRepository, IDossierPermisService
from .entity import DossierPermisEntity


class DossierPermisService(IDossierPermisService):
	def __init__(
			self, 
			repository: IDossierPermisRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		dossier_permis = self.repository.get_by_id(id)
		if dossier_permis is None: raise NotFound('dossier_permis not found')
		return dossier_permis
		
	def save(self, validated: DossierPermisEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DossierPermisEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, dossier_permis=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)