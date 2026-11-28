from werkzeug.exceptions import NotFound

from .abstraction import INavireRepository, INavireService
from .entity import NavireEntity


class NavireService(INavireService):
	def __init__(
			self, 
			repository: INavireRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		navire = self.repository.get_by_id(id)
		if navire is None: raise NotFound('navire not found')
		return navire
		
	def save(self, validated: NavireEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: NavireEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, navire=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)