from werkzeug.exceptions import NotFound

from .abstraction import IEquipementSauvetageRepository, IEquipementSauvetageService
from .entity import EquipementSauvetageEntity


class EquipementSauvetageService(IEquipementSauvetageService):
	def __init__(
			self, 
			repository: IEquipementSauvetageRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		equipement_sauvetage = self.repository.get_by_id(id)
		if equipement_sauvetage is None: raise NotFound('equipement_sauvetage not found')
		return equipement_sauvetage
		
	def save(self, validated: EquipementSauvetageEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: EquipementSauvetageEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, equipement_sauvetage=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)