from werkzeug.exceptions import NotFound

from .abstraction import IAuthorityRepository, IAuthorityService
from .entity import AuthorityEntity


class AuthorityService(IAuthorityService):
	def __init__(
			self, 
			repository: IAuthorityRepository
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
		authority = self.repository.get_by_id(id)
		if authority is None: raise NotFound('authority not found')
		return authority
	
	def find_by_user_id(self, id: int | None, user_id: int):
		if id is None: raise NotFound('authority not found')
		authority = self.repository.get_by_user_id(id=id, user_id=user_id)
		if authority is None: raise NotFound('authority not found')
		return authority
		
	def save(self, validated: AuthorityEntity):
		return self.repository.save(validated)
		
	def save_by_user_id(
		self, validated: AuthorityEntity, user_id: int
	):
		validated.user_id = user_id
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AuthorityEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, authority=validated)
		
	def update_by_user_id(
		self, id: int, validated: AuthorityEntity, user_id: int
	):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.update(id=id, authority=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
		
	def delete_by_user_id(self, id: int, user_id):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.delete(id)