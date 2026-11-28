from werkzeug.exceptions import NotFound

from .abstraction import IConditionValidationStepRepository, IConditionValidationStepService
from .entity import ConditionValidationStepEntity


class ConditionValidationStepService(IConditionValidationStepService):
	def __init__(
			self, 
			repository: IConditionValidationStepRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		condition_validation_step = self.repository.get_by_id(id)
		if condition_validation_step is None: raise NotFound('condition_validation_step not found')
		return condition_validation_step
		
	def save(self, validated: ConditionValidationStepEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ConditionValidationStepEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, condition_validation_step=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)