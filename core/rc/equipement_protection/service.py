from werkzeug.exceptions import NotFound

from .abstraction import IEquipementProtectionRepository, IEquipementProtectionService
from .entity import EquipementProtectionEntity


class EquipementProtectionService(IEquipementProtectionService):
	def __init__(
			self, 
			repository: IEquipementProtectionRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		equipement_protection = self.repository.get_by_id(id)
		if equipement_protection is None: raise NotFound('equipement_protection not found')
		return equipement_protection
		
	def save(self, validated: EquipementProtectionEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: EquipementProtectionEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, equipement_protection=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)