from werkzeug.exceptions import NotFound

from .abstraction import IHygieneRepository, IHygieneService
from .entity import HygieneEntity


class HygieneService(IHygieneService):
	def __init__(
			self, 
			repository: IHygieneRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		hygiene = self.repository.get_by_id(id)
		if hygiene is None: raise NotFound('hygiene not found')
		return hygiene
		
	def save(self, validated: HygieneEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: HygieneEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, hygiene=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)