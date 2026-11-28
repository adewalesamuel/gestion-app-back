from werkzeug.exceptions import NotFound

from .abstraction import INotificationRepository, INotificationService
from .entity import NotificationEntity


class NotificationService(INotificationService):
	def __init__(
			self, 
			repository: INotificationRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		notification = self.repository.get_by_id(id)
		if notification is None: raise NotFound('notification not found')
		return notification
		
	def save(self, validated: NotificationEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: NotificationEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, notification=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)