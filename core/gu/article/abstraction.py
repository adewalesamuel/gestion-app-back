from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.article import Article
from .entity import ArticleEntity

class IArticleFactory(ABC):
	@abstractmethod
	def entity_to_model(self, article: ArticleEntity) -> Article: ...
	
	@abstractmethod
	def model_to_entity(self, model: Article) -> ArticleEntity: ...

	
class IArticleValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ArticleEntity: ...


class IArticleSerializer(ABC):
	@abstractmethod
	def serialize(self, article: ArticleEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, articles: List[ArticleEntity]
	) -> Any: ...

	
class IArticleRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ArticleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[ArticleEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ArticleEntity | None: ...
	
	@abstractmethod
	def get_by_user_id(
		self, id: int, user_id: int
	) -> ArticleEntity | None: ...
	
	@abstractmethod
	def save(self, article: ArticleEntity) -> ArticleEntity: ...

	@abstractmethod
	def update(self, id: int, article: ArticleEntity) -> ArticleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ArticleEntity: ...


class IArticleService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ArticleEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]: ...
		
	@abstractmethod
	def get_all_by_user_id(
		self, user_id: int
	) -> List[ArticleEntity]: ...

	@abstractmethod
	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[ArticleEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ArticleEntity: ...
	
	@abstractmethod
	def find_by_user_id(
		self, id: int | None, user_id: int
	) -> ArticleEntity: ...

	@abstractmethod
	def save(self, validated: ArticleEntity) -> ArticleEntity: ...
	
	@abstractmethod
	def save_by_user_id(
		self, validated: ArticleEntity, user_id: int
	) -> ArticleEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ArticleEntity
	) -> ArticleEntity: ...
	 
	@abstractmethod
	def update_by_user_id(
		self, id: int, validated: ArticleEntity, user_id: int
	) -> ArticleEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ArticleEntity: ...
	
	@abstractmethod
	def delete_by_user_id(
		self, id: int, user_id: int
	) -> ArticleEntity: ...