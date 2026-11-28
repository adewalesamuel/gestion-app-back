from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.representant import Representant
from .abstraction import IRepresentantFactory, IRepresentantRepository
from .entity import RepresentantEntity

class RepresentantRepository(IRepresentantRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IRepresentantFactory
	):
		self.model = Representant
		self.session = session
		self.factory = factory

	def get_all(self) -> List[RepresentantEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		representants = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(representants)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RepresentantEntity], dict[str, Any]]:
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
		representants =  representants = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		representant_list = list(representants)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(representant_list[:]),
			'total': total,
		}

		return (
			representant_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> RepresentantEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		representant = self.factory.model_to_entity(model)
		return representant
	
	def save(self, representant: RepresentantEntity) -> RepresentantEntity:
		model = self.model()
		
		model.representant_id = representant.representant_id or model.representant_id
		model.fonction = representant.fonction or model.fonction
		
		self.session.add(model)
		self.session.commit()

		representant = self.factory.model_to_entity(model)

		return representant

	def update(self, id: int, representant: RepresentantEntity) -> RepresentantEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return representant
		
		model.representant_id = representant.representant_id or model.representant_id
		model.fonction = representant.fonction or model.fonction
		
		self.session.commit()

		representant = self.factory.model_to_entity(model)

		return representant

	def delete(self, id: int) -> RepresentantEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		representant = self.factory.model_to_entity(model)

		if model is None: return representant

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return representant