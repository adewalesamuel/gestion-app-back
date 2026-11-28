from typing import Any, List

from ....schemas.re.notification import NotificationSchema
from .abstraction import INotificationFactory, INotificationSerializer
from .entity import NotificationEntity

class NotificationSerializer(INotificationSerializer):
	def __init__(self, factory: INotificationFactory):
		self.schema = NotificationSchema
		self.factory = factory

	def serialize(self, notification: NotificationEntity):
		model = self.factory.entity_to_model(notification)
		return self.schema().dump(model)

	def serialize_many(
		self, notifications: List[NotificationEntity]
	) -> Any:
		model_list = map(
			lambda notification: self.factory.entity_to_model(notification),
			notifications
		)
		return self.schema(many=True).dump(list(model_list))