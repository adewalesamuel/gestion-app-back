from werkzeug.exceptions import NotFound

from .abstraction import IWorkflowRepository, IWorkflowService
from .entity import WorkflowEntity


class WorkflowService(IWorkflowService):
	def __init__(
			self, 
			repository: IWorkflowRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		workflow = self.repository.get_by_id(id)
		if workflow is None: raise NotFound('workflow not found')
		return workflow
		
	def save(self, validated: WorkflowEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: WorkflowEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, workflow=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)