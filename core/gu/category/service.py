from werkzeug.exceptions import NotFound

from .abstraction import ICategoryRepository, ICategoryService
from .entity import CategoryEntity


class CategoryService(ICategoryService):
	def __init__(
			self, 
			repository: ICategoryRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		category = self.repository.get_by_id(id)
		if category is None: raise NotFound('category not found')
		return category
		
	def save(self, validated: CategoryEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CategoryEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, category=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)