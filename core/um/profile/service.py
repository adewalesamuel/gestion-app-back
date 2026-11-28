from werkzeug.exceptions import NotFound

from .abstraction import IProfileRepository, IProfileService
from .entity import ProfileEntity


class ProfileService(IProfileService):
	def __init__(
			self, 
			repository: IProfileRepository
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
		profile = self.repository.get_by_id(id)
		if profile is None: raise NotFound('profile not found')
		return profile
	
	def find_by_user_id(self, id: int | None, user_id: int):
		if id is None: raise NotFound('profile not found')
		profile = self.repository.get_by_user_id(id=id, user_id=user_id)
		if profile is None: raise NotFound('profile not found')
		return profile
		
	def save(self, validated: ProfileEntity):
		return self.repository.save(validated)
		
	def save_by_user_id(
		self, validated: ProfileEntity, user_id: int
	):
		validated.user_id = user_id
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ProfileEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, profile=validated)
		
	def update_by_user_id(
		self, id: int, validated: ProfileEntity, user_id: int
	):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.update(id=id, profile=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
		
	def delete_by_user_id(self, id: int, user_id):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.delete(id)