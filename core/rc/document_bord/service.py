from werkzeug.exceptions import NotFound

from .abstraction import IDocumentBordRepository, IDocumentBordService
from .entity import DocumentBordEntity


class DocumentBordService(IDocumentBordService):
	def __init__(
			self, 
			repository: IDocumentBordRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		document_bord = self.repository.get_by_id(id)
		if document_bord is None: raise NotFound('document_bord not found')
		return document_bord
		
	def save(self, validated: DocumentBordEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: DocumentBordEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, document_bord=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)