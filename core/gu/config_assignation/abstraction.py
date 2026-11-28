from abc import ABC, abstractmethod
from typing import Any, List

from ....models.gu.config_assignation import ConfigAssignation
from .entity import ConfigAssignationEntity

class IConfigAssignationFactory(ABC):
	@abstractmethod
	def entity_to_model(self, config_assignation: ConfigAssignationEntity) -> ConfigAssignation: ...
	
	@abstractmethod
	def model_to_entity(self, model: ConfigAssignation) -> ConfigAssignationEntity: ...

	
class IConfigAssignationValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> ConfigAssignationEntity: ...


class IConfigAssignationSerializer(ABC):
	@abstractmethod
	def serialize(self, config_assignation: ConfigAssignationEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, config_assignations: List[ConfigAssignationEntity]
	) -> Any: ...

	
class IConfigAssignationRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[ConfigAssignationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConfigAssignationEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> ConfigAssignationEntity | None: ...
	
	@abstractmethod
	def save(self, config_assignation: ConfigAssignationEntity) -> ConfigAssignationEntity: ...

	@abstractmethod
	def update(self, id: int, config_assignation: ConfigAssignationEntity) -> ConfigAssignationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ConfigAssignationEntity: ...


class IConfigAssignationService(ABC):
	@abstractmethod
	def get_all(self,) -> List[ConfigAssignationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConfigAssignationEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> ConfigAssignationEntity: ...

	@abstractmethod
	def save(self, validated: ConfigAssignationEntity) -> ConfigAssignationEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: ConfigAssignationEntity
	) -> ConfigAssignationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> ConfigAssignationEntity: ...