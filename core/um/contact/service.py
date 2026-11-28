from werkzeug.exceptions import NotFound

from .abstraction import IContactRepository, IContactService
from .entity import ContactEntity


class ContactService(IContactService):
	def __init__(
			self, 
			repository: IContactRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		contact = self.repository.get_by_id(id)
		if contact is None: raise NotFound('contact not found')
		return contact
		
	def save(self, validated: ContactEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ContactEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, contact=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)