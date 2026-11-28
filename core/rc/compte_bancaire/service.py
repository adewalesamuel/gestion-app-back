from werkzeug.exceptions import NotFound

from .abstraction import ICompteBancaireRepository, ICompteBancaireService
from .entity import CompteBancaireEntity


class CompteBancaireService(ICompteBancaireService):
	def __init__(
			self, 
			repository: ICompteBancaireRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		compte_bancaire = self.repository.get_by_id(id)
		if compte_bancaire is None: raise NotFound('compte_bancaire not found')
		return compte_bancaire
		
	def save(self, validated: CompteBancaireEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CompteBancaireEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, compte_bancaire=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)