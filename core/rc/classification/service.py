from werkzeug.exceptions import NotFound

from .abstraction import IClassificationRepository, IClassificationService
from .entity import ClassificationEntity


class ClassificationService(IClassificationService):
	def __init__(
			self, 
			repository: IClassificationRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		classification = self.repository.get_by_id(id)
		if classification is None: raise NotFound('classification not found')
		return classification
		
	def save(self, validated: ClassificationEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ClassificationEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, classification=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)