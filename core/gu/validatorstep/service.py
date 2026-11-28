from werkzeug.exceptions import NotFound

from .abstraction import IValidatorStepRepository, IValidatorStepService
from .entity import ValidatorStepEntity


class ValidatorStepService(IValidatorStepService):
	def __init__(
			self, 
			repository: IValidatorStepRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		validatorstep = self.repository.get_by_id(id)
		if validatorstep is None: raise NotFound('validatorstep not found')
		return validatorstep
		
	def save(self, validated: ValidatorStepEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ValidatorStepEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, validatorstep=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)