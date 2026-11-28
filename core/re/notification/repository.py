from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.notification import Notification
from .abstraction import INotificationFactory, INotificationRepository
from .entity import NotificationEntity

class NotificationRepository(INotificationRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: INotificationFactory
	):
		self.model = Notification
		self.session = session
		self.factory = factory

	def get_all(self) -> List[NotificationEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		notifications = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(notifications)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NotificationEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		notifications =  notifications = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		notification_list = list(notifications)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(notification_list[:]),
			'total': total,
		}

		return (
			notification_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> NotificationEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		notification = self.factory.model_to_entity(model)
		return notification
	
	def save(self, notification: NotificationEntity) -> NotificationEntity:
		model = self.model()
		
		model.ordre_recette_id = notification.ordre_recette_id or model.ordre_recette_id
		model.type_notification = notification.type_notification or model.type_notification
		model.message = notification.message or model.message
		model.destinataire = notification.destinataire or model.destinataire
		model.date_envoi = notification.date_envoi or model.date_envoi
		model.statut_envoi = notification.statut_envoi or model.statut_envoi
		
		self.session.add(model)
		self.session.commit()

		notification = self.factory.model_to_entity(model)

		return notification

	def update(self, id: int, notification: NotificationEntity) -> NotificationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return notification
		
		model.ordre_recette_id = notification.ordre_recette_id or model.ordre_recette_id
		model.type_notification = notification.type_notification or model.type_notification
		model.message = notification.message or model.message
		model.destinataire = notification.destinataire or model.destinataire
		model.date_envoi = notification.date_envoi or model.date_envoi
		model.statut_envoi = notification.statut_envoi or model.statut_envoi
		
		self.session.commit()

		notification = self.factory.model_to_entity(model)

		return notification

	def delete(self, id: int) -> NotificationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		notification = self.factory.model_to_entity(model)

		if model is None: return notification

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return notification