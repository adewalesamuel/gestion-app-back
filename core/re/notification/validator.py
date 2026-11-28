from typing import Any

from ....schemas.re.notification import NotificationSchema
from .abstraction import INotificationValidator
from .entity import NotificationEntity

class NotificationValidator(INotificationValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = NotificationSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> NotificationEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		notification = NotificationEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			type_notification=data_to_dict.get('type_notification', None),
			message=data_to_dict.get('message', None),
			destinataire=data_to_dict.get('destinataire', None),
			date_envoi=data_to_dict.get('date_envoi', None),
			statut_envoi=data_to_dict.get('statut_envoi', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return notification