from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.notification import Notification
from .entity import NotificationEntity

class INotificationFactory(ABC):
	@abstractmethod
	def entity_to_model(self, notification: NotificationEntity) -> Notification: ...
	
	@abstractmethod
	def model_to_entity(self, model: Notification) -> NotificationEntity: ...

	
class INotificationValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> NotificationEntity: ...


class INotificationSerializer(ABC):
	@abstractmethod
	def serialize(self, notification: NotificationEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, notifications: List[NotificationEntity]
	) -> Any: ...

	
class INotificationRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[NotificationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NotificationEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> NotificationEntity | None: ...
	
	@abstractmethod
	def save(self, notification: NotificationEntity) -> NotificationEntity: ...

	@abstractmethod
	def update(self, id: int, notification: NotificationEntity) -> NotificationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NotificationEntity: ...


class INotificationService(ABC):
	@abstractmethod
	def get_all(self,) -> List[NotificationEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NotificationEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> NotificationEntity: ...

	@abstractmethod
	def save(self, validated: NotificationEntity) -> NotificationEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: NotificationEntity
	) -> NotificationEntity: ...

	@abstractmethod
	def delete(self, id: int) -> NotificationEntity: ...