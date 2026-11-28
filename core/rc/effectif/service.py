from werkzeug.exceptions import NotFound

from .abstraction import IEffectifRepository, IEffectifService
from .entity import EffectifEntity


class EffectifService(IEffectifService):
	def __init__(
			self, 
			repository: IEffectifRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		effectif = self.repository.get_by_id(id)
		if effectif is None: raise NotFound('effectif not found')
		return effectif
		
	def save(self, validated: EffectifEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: EffectifEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, effectif=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)