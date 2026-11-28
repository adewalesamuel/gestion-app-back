from werkzeug.exceptions import NotFound

from .abstraction import IClientRepository, IClientService
from .entity import ClientEntity


class ClientService(IClientService):
	def __init__(
			self, 
			repository: IClientRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		client = self.repository.get_by_id(id)
		if client is None: raise NotFound('client not found')
		return client
		
	def save(self, validated: ClientEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: ClientEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, client=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)