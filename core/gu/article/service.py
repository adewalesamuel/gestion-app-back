from werkzeug.exceptions import NotFound

from .abstraction import IArticleRepository, IArticleService
from .entity import ArticleEntity


class ArticleService(IArticleService):
	def __init__(
			self, 
			repository: IArticleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
	
	def get_all_by_user_id(self, user_id: int):
		return self.repository.get_all_by_user_id(user_id)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	):
		return (
			self.repository.get_paginated_by_user_id(
				user_id, page, page_size
			)
		)
		
	def find_by_id(self, id: int):
		article = self.repository.get_by_id(id)
		if article is None: raise NotFound('article not found')
		return article
	
	def find_by_user_id(self, id: int | None, user_id: int):
		if id is None: raise NotFound('article not found')
		article = self.repository.get_by_user_id(id=id, user_id=user_id)
		if article is None: raise NotFound('article not found')
		return article
		
	def save(self, validated: ArticleEntity):
		return self.repository.save(validated)
		
	def save_by_user_id(
		self, validated: ArticleEntity, user_id: int
	):
		validated.user_id = user_id
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ArticleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, article=validated)
		
	def update_by_user_id(
		self, id: int, validated: ArticleEntity, user_id: int
	):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.update(id=id, article=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
		
	def delete_by_user_id(self, id: int, user_id):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.delete(id)