from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.family import Family
from .abstraction import IFamilyFactory, IFamilyRepository
from .entity import FamilyEntity

class FamilyRepository(IFamilyRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IFamilyFactory
	):
		self.model = Family
		self.session = session
		self.factory = factory

	def get_all(self) -> List[FamilyEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		familys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(familys)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FamilyEntity], dict[str, Any]]:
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
		familys =  familys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		family_list = list(familys)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(family_list[:]),
			'total': total,
		}

		return (
			family_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> FamilyEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		family = self.factory.model_to_entity(model)
		return family
	
	def save(self, family: FamilyEntity) -> FamilyEntity:
		model = self.model()
		
		model.family_id = family.family_id or model.family_id
		model.title = family.title or model.title
		model.description = family.description or model.description
		model.price = family.price or model.price
		model.code = family.code or model.code
		model.createdby = family.createdby or model.createdby
		model.updatedby = family.updatedby or model.updatedby
		
		self.session.add(model)
		self.session.commit()

		family = self.factory.model_to_entity(model)

		return family

	def update(self, id: int, family: FamilyEntity) -> FamilyEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return family
		
		model.family_id = family.family_id or model.family_id
		model.title = family.title or model.title
		model.description = family.description or model.description
		model.price = family.price or model.price
		model.code = family.code or model.code
		model.createdby = family.createdby or model.createdby
		model.updatedby = family.updatedby or model.updatedby
		
		self.session.commit()

		family = self.factory.model_to_entity(model)

		return family

	def delete(self, id: int) -> FamilyEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		family = self.factory.model_to_entity(model)

		if model is None: return family

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return family