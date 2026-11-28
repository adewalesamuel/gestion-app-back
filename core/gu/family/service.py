from werkzeug.exceptions import NotFound

from .abstraction import IFamilyRepository, IFamilyService
from .entity import FamilyEntity


class FamilyService(IFamilyService):
	def __init__(
			self, 
			repository: IFamilyRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		family = self.repository.get_by_id(id)
		if family is None: raise NotFound('family not found')
		return family
		
	def save(self, validated: FamilyEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: FamilyEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, family=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)