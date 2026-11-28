from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.document_bord import DocumentBord
from .abstraction import IDocumentBordFactory, IDocumentBordRepository
from .entity import DocumentBordEntity

class DocumentBordRepository(IDocumentBordRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDocumentBordFactory
	):
		self.model = DocumentBord
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DocumentBordEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		document_bords = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(document_bords)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DocumentBordEntity], dict[str, Any]]:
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
		document_bords =  document_bords = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		document_bord_list = list(document_bords)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(document_bord_list[:]),
			'total': total,
		}

		return (
			document_bord_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DocumentBordEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		document_bord = self.factory.model_to_entity(model)
		return document_bord
	
	def save(self, document_bord: DocumentBordEntity) -> DocumentBordEntity:
		model = self.model()
		
		model.typeDocument = document_bord.typeDocument or model.typeDocument
		model.numeroDocument = document_bord.numeroDocument or model.numeroDocument
		model.dateEmission = document_bord.dateEmission or model.dateEmission
		model.dateExpiration = document_bord.dateExpiration or model.dateExpiration
		model.organismeEmetteur = document_bord.organismeEmetteur or model.organismeEmetteur
		
		self.session.add(model)
		self.session.commit()

		document_bord = self.factory.model_to_entity(model)

		return document_bord

	def update(self, id: int, document_bord: DocumentBordEntity) -> DocumentBordEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return document_bord
		
		model.typeDocument = document_bord.typeDocument or model.typeDocument
		model.numeroDocument = document_bord.numeroDocument or model.numeroDocument
		model.dateEmission = document_bord.dateEmission or model.dateEmission
		model.dateExpiration = document_bord.dateExpiration or model.dateExpiration
		model.organismeEmetteur = document_bord.organismeEmetteur or model.organismeEmetteur
		
		self.session.commit()

		document_bord = self.factory.model_to_entity(model)

		return document_bord

	def delete(self, id: int) -> DocumentBordEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		document_bord = self.factory.model_to_entity(model)

		if model is None: return document_bord

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return document_bord