from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.document import UM_Document
from .abstraction import IDocumentFactory, IDocumentRepository
from .entity import DocumentEntity

class DocumentRepository(IDocumentRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDocumentFactory
	):
		self.model = UM_Document
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DocumentEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		documents = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(documents)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentEntity], dict[str, Any]]:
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
		documents =  documents = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		document_list = list(documents)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(document_list[:]),
			'total': total,
		}

		return (
			document_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DocumentEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		document = self.factory.model_to_entity(model)
		return document
	
	def save(self, document: DocumentEntity) -> DocumentEntity:
		model = self.model()
		
		model.profile_id = document.profile_id or model.profile_id
		model.type = document.type or model.type
		model.number = document.number or model.number
		model.expired_at = document.expired_at or model.expired_at
		model.doc_link = document.doc_link or model.doc_link
		
		self.session.add(model)
		self.session.commit()

		document = self.factory.model_to_entity(model)

		return document

	def update(self, id: int, document: DocumentEntity) -> DocumentEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return document
		
		model.profile_id = document.profile_id or model.profile_id
		model.type = document.type or model.type
		model.number = document.number or model.number
		model.expired_at = document.expired_at or model.expired_at
		model.doc_link = document.doc_link or model.doc_link
		
		self.session.commit()

		document = self.factory.model_to_entity(model)

		return document

	def delete(self, id: int) -> DocumentEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		document = self.factory.model_to_entity(model)

		if model is None: return document

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return document