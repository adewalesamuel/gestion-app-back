from werkzeug.exceptions import NotFound

from .abstraction import ISuiviWorkflowRepository, ISuiviWorkflowService
from .entity import SuiviWorkflowEntity


class SuiviWorkflowService(ISuiviWorkflowService):
	def __init__(
			self, 
			repository: ISuiviWorkflowRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		suivi_workflow = self.repository.get_by_id(id)
		if suivi_workflow is None: raise NotFound('suivi_workflow not found')
		return suivi_workflow
		
	def save(self, validated: SuiviWorkflowEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: SuiviWorkflowEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, suivi_workflow=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)