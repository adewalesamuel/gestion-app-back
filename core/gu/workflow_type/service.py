from werkzeug.exceptions import NotFound

from .abstraction import IWorkflowTypeRepository, IWorkflowTypeService
from .entity import WorkflowTypeEntity


class WorkflowTypeService(IWorkflowTypeService):
	def __init__(
			self, 
			repository: IWorkflowTypeRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		workflow_type = self.repository.get_by_id(id)
		if workflow_type is None: raise NotFound('workflow_type not found')
		return workflow_type
		
	def save(self, validated: WorkflowTypeEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: WorkflowTypeEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, workflow_type=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)