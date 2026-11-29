from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.document import GU_Document
from .entity import DocumentEntity

class IDocumentFactory(ABC):
	@abstractmethod
	def entity_to_model(self, document: DocumentEntity) -> GU_Document: ...
	
	@abstractmethod
	def model_to_entity(self, model: GU_Document) -> DocumentEntity: ...

	
class IDocumentValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> DocumentEntity: ...


class IDocumentSerializer(ABC):
	@abstractmethod
	def serialize(self, document: DocumentEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, documents: List[DocumentEntity]
	) -> Any: ...

	
class IDocumentRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[DocumentEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> DocumentEntity | None: ...
	
	@abstractmethod
	def save(self, document: DocumentEntity) -> DocumentEntity: ...

	@abstractmethod
	def update(self, id: int, document: DocumentEntity) -> DocumentEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DocumentEntity: ...


class IDocumentService(ABC):
	@abstractmethod
	def get_all(self,) -> List[DocumentEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> DocumentEntity: ...

	@abstractmethod
	def save(self, validated: DocumentEntity) -> DocumentEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: DocumentEntity
	) -> DocumentEntity: ...

	@abstractmethod
	def delete(self, id: int) -> DocumentEntity: ...