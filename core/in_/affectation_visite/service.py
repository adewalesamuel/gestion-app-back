from werkzeug.exceptions import NotFound

from .abstraction import IAffectationVisiteRepository, IAffectationVisiteService
from .entity import AffectationVisiteEntity


class AffectationVisiteService(IAffectationVisiteService):
	def __init__(
			self, 
			repository: IAffectationVisiteRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		affectation_visite = self.repository.get_by_id(id)
		if affectation_visite is None: raise NotFound('affectation_visite not found')
		return affectation_visite
		
	def save(self, validated: AffectationVisiteEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AffectationVisiteEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, affectation_visite=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)