from werkzeug.exceptions import NotFound

from .abstraction import IDocumentRepository, IDocumentService
from .entity import DocumentEntity


class DocumentService(IDocumentService):
	def __init__(
			self, 
			repository: IDocumentRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		document = self.repository.get_by_id(id)
		if document is None: raise NotFound('document not found')
		return document
		
	def save(self, validated: DocumentEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DocumentEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, document=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)