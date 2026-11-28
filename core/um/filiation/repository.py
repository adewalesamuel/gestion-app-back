from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.filiation import Filiation
from .abstraction import IFiliationFactory, IFiliationRepository
from .entity import FiliationEntity

class FiliationRepository(IFiliationRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IFiliationFactory
	):
		self.model = Filiation
		self.session = session
		self.factory = factory

	def get_all(self) -> List[FiliationEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		filiations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(filiations)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[FiliationEntity], dict[str, Any]]:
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
		filiations =  filiations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		filiation_list = list(filiations)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(filiation_list[:]),
			'total': total,
		}

		return (
			filiation_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> FiliationEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		filiation = self.factory.model_to_entity(model)
		return filiation
	
	def save(self, filiation: FiliationEntity) -> FiliationEntity:
		model = self.model()
		
		model.profile_id = filiation.profile_id or model.profile_id
		model.fullname = filiation.fullname or model.fullname
		model.parent = filiation.parent or model.parent
		
		self.session.add(model)
		self.session.commit()

		filiation = self.factory.model_to_entity(model)

		return filiation

	def update(self, id: int, filiation: FiliationEntity) -> FiliationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return filiation
		
		model.profile_id = filiation.profile_id or model.profile_id
		model.fullname = filiation.fullname or model.fullname
		model.parent = filiation.parent or model.parent
		
		self.session.commit()

		filiation = self.factory.model_to_entity(model)

		return filiation

	def delete(self, id: int) -> FiliationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		filiation = self.factory.model_to_entity(model)

		if model is None: return filiation

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return filiation