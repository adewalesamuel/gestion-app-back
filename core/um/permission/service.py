from werkzeug.exceptions import NotFound

from .abstraction import IPermissionRepository, IPermissionService
from .entity import PermissionEntity


class PermissionService(IPermissionService):
	def __init__(
			self, 
			repository: IPermissionRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		permission = self.repository.get_by_id(id)
		if permission is None: raise NotFound('permission not found')
		return permission
		
	def save(self, validated: PermissionEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PermissionEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, permission=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)