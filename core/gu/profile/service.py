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
		
	def find_by_id(self, id: int):
		profile = self.repository.get_by_id(id)
		if profile is None: raise NotFound('profile not found')
		return profile
		
	def save(self, validated: ProfileEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ProfileEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, profile=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)