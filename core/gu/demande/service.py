from werkzeug.exceptions import NotFound

from .abstraction import IDemandeRepository, IDemandeService
from .entity import DemandeEntity


class DemandeService(IDemandeService):
	def __init__(
			self, 
			repository: IDemandeRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
	
	def get_all_by_user_id(self, user_id: int):
		return self.repository.get_all_by_user_id(user_id)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	):
		return (
			self.repository.get_paginated_by_user_id(
				user_id, page, page_size
			)
		)
		
	def find_by_id(self, id: int):
		demande = self.repository.get_by_id(id)
		if demande is None: raise NotFound('demande not found')
		return demande
	
	def find_by_user_id(self, id: int | None, user_id: int):
		if id is None: raise NotFound('demande not found')
		demande = self.repository.get_by_user_id(id=id, user_id=user_id)
		if demande is None: raise NotFound('demande not found')
		return demande
		
	def save(self, validated: DemandeEntity):
		return self.repository.save(validated)
		
	def save_by_user_id(
		self, validated: DemandeEntity, user_id: int
	):
		validated.user_id = user_id
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DemandeEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, demande=validated)
		
	def update_by_user_id(
		self, id: int, validated: DemandeEntity, user_id: int
	):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.update(id=id, demande=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
		
	def delete_by_user_id(self, id: int, user_id):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.delete(id)