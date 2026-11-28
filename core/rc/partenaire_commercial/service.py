from werkzeug.exceptions import NotFound

from .abstraction import IPartenaireCommercialRepository, IPartenaireCommercialService
from .entity import PartenaireCommercialEntity


class PartenaireCommercialService(IPartenaireCommercialService):
	def __init__(
			self, 
			repository: IPartenaireCommercialRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		partenaire_commercial = self.repository.get_by_id(id)
		if partenaire_commercial is None: raise NotFound('partenaire_commercial not found')
		return partenaire_commercial
		
	def save(self, validated: PartenaireCommercialEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PartenaireCommercialEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, partenaire_commercial=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)