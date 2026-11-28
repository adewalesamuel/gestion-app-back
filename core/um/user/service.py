from werkzeug.exceptions import NotFound

from .abstraction import IUserRepository, IUserService
from .entity import UserEntity


class UserService(IUserService):
	def __init__(
			self, 
			repository: IUserRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		user = self.repository.get_by_id(id)
		if user is None: raise NotFound('user not found')
		return user
		
	def save(self, validated: UserEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: UserEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, user=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)