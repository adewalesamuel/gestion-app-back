from abc import ABC, abstractmethod
from typing import Any, List

from ....models.rc.classification import Classification
from .entity import ClassificationEntity

class IClassificationFactory(ABC):
	@abstractmethod
	def entity_to_model(self, classification: ClassificationEntity) -> Classification: ...
	
	@abstractmethod
	def model_to_entity(self, model: Classification) -> ClassificationEntity: ...

	
class IClassificationValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ClassificationEntity: ...


class IClassificationSerializer(ABC):
	@abstractmethod
	def serialize(self, classification: ClassificationEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, classifications: List[ClassificationEntity]
	) -> Any: ...

	
class IClassificationRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ClassificationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClassificationEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ClassificationEntity | None: ...
	
	@abstractmethod
	def save(self, classification: ClassificationEntity) -> ClassificationEntity: ...

	@abstractmethod
	def update(self, id: int, classification: ClassificationEntity) -> ClassificationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ClassificationEntity: ...


class IClassificationService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ClassificationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClassificationEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ClassificationEntity: ...

	@abstractmethod
	def save(self, validated: ClassificationEntity) -> ClassificationEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ClassificationEntity
	) -> ClassificationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ClassificationEntity: ...