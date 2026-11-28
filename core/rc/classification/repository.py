from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.classification import Classification
from .abstraction import IClassificationFactory, IClassificationRepository
from .entity import ClassificationEntity

class ClassificationRepository(IClassificationRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IClassificationFactory
	):
		self.model = Classification
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ClassificationEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		classifications = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(classifications)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClassificationEntity], dict[str, Any]]:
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
		classifications =  classifications = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		classification_list = list(classifications)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(classification_list[:]),
			'total': total,
		}

		return (
			classification_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ClassificationEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		classification = self.factory.model_to_entity(model)
		return classification
	
	def save(self, classification: ClassificationEntity) -> ClassificationEntity:
		model = self.model()
		
		model.classification_id = classification.classification_id or model.classification_id
		model.code = classification.code or model.code
		model.libelle = classification.libelle or model.libelle
		
		self.session.add(model)
		self.session.commit()

		classification = self.factory.model_to_entity(model)

		return classification

	def update(self, id: int, classification: ClassificationEntity) -> ClassificationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return classification
		
		model.classification_id = classification.classification_id or model.classification_id
		model.code = classification.code or model.code
		model.libelle = classification.libelle or model.libelle
		
		self.session.commit()

		classification = self.factory.model_to_entity(model)

		return classification

	def delete(self, id: int) -> ClassificationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		classification = self.factory.model_to_entity(model)

		if model is None: return classification

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return classification