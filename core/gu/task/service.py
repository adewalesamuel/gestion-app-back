from werkzeug.exceptions import NotFound

from .abstraction import ITaskRepository, ITaskService
from .entity import TaskEntity


class TaskService(ITaskService):
	def __init__(
			self, 
			repository: ITaskRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		task = self.repository.get_by_id(id)
		if task is None: raise NotFound('task not found')
		return task
		
	def save(self, validated: TaskEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: TaskEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, task=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)