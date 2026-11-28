from werkzeug.exceptions import NotFound

from .abstraction import IUtilisateurRepository, IUtilisateurService
from .entity import UtilisateurEntity


class UtilisateurService(IUtilisateurService):
	def __init__(
			self, 
			repository: IUtilisateurRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		utilisateur = self.repository.get_by_id(id)
		if utilisateur is None: raise NotFound('utilisateur not found')
		return utilisateur
		
	def save(self, validated: UtilisateurEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: UtilisateurEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, utilisateur=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)