from werkzeug.exceptions import NotFound

from .abstraction import IDemandeStepRepository, IDemandeStepService
from .entity import DemandeStepEntity


class DemandeStepService(IDemandeStepService):
	def __init__(
			self, 
			repository: IDemandeStepRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		demandestep = self.repository.get_by_id(id)
		if demandestep is None: raise NotFound('demandestep not found')
		return demandestep
		
	def save(self, validated: DemandeStepEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DemandeStepEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, demandestep=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)