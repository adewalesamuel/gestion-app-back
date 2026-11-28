from werkzeug.exceptions import NotFound

from .abstraction import IStepRepository, IStepService
from .entity import StepEntity


class StepService(IStepService):
	def __init__(
			self, 
			repository: IStepRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		step = self.repository.get_by_id(id)
		if step is None: raise NotFound('step not found')
		return step
		
	def save(self, validated: StepEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: StepEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, step=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)