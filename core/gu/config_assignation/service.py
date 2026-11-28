from werkzeug.exceptions import NotFound

from .abstraction import IConfigAssignationRepository, IConfigAssignationService
from .entity import ConfigAssignationEntity


class ConfigAssignationService(IConfigAssignationService):
	def __init__(
			self, 
			repository: IConfigAssignationRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		config_assignation = self.repository.get_by_id(id)
		if config_assignation is None: raise NotFound('config_assignation not found')
		return config_assignation
		
	def save(self, validated: ConfigAssignationEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ConfigAssignationEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, config_assignation=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)