import dateutil
from datetime import datetime

from ....models.re.notification import Notification
from .abstraction import INotificationFactory
from .entity import NotificationEntity

class NotificationFactory(INotificationFactory):
	def __int__(self):
		pass

	def entity_to_model(self, notification: NotificationEntity) -> Notification:
		return Notification(
			id=notification.id,
			ordre_recette_id=notification.ordre_recette_id,
			type_notification=notification.type_notification,
			message=notification.message,
			destinataire=notification.destinataire,
			date_envoi=notification.date_envoi,
			statut_envoi=notification.statut_envoi,
			created_at=self.parse_str_to_date(notification.created_at),
			updated_at=self.parse_str_to_date(notification.updated_at),
			deleted_at=self.parse_str_to_date(notification.deleted_at),
		)

	def model_to_entity(self, model: Notification) -> NotificationEntity:
		return NotificationEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			type_notification=model.type_notification,
			message=model.message,
			destinataire=model.destinataire,
			date_envoi=model.date_envoi,
			statut_envoi=model.statut_envoi,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None