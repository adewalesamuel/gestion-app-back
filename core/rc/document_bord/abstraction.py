from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.document_bord import DocumentBord
from .entity import DocumentBordEntity

class IDocumentBordFactory(ABC):
	@abstractmethod
	def entity_to_model(self, document_bord: DocumentBordEntity) -> DocumentBord: ...
	
	@abstractmethod
	def model_to_entity(self, model: DocumentBord) -> DocumentBordEntity: ...

	
class IDocumentBordValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DocumentBordEntity: ...


class IDocumentBordSerializer(ABC):
	@abstractmethod
	def serialize(self, document_bord: DocumentBordEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, document_bords: List[DocumentBordEntity]
	) -> Any: ...

	
class IDocumentBordRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DocumentBordEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentBordEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DocumentBordEntity | None: ...
	
	@abstractmethod
	def save(self, document_bord: DocumentBordEntity) -> DocumentBordEntity: ...

	@abstractmethod
	def update(self, id: int, document_bord: DocumentBordEntity) -> DocumentBordEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DocumentBordEntity: ...


class IDocumentBordService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DocumentBordEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentBordEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DocumentBordEntity: ...

	@abstractmethod
	def save(self, validated: DocumentBordEntity) -> DocumentBordEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DocumentBordEntity
	) -> DocumentBordEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DocumentBordEntity: ...