from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.demarche import Demarche
from .abstraction import IDemarcheFactory, IDemarcheRepository
from .entity import DemarcheEntity

class DemarcheRepository(IDemarcheRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDemarcheFactory
	):
		self.model = Demarche
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DemarcheEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		demarches = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demarches)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemarcheEntity], dict[str, Any]]:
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
		demarches =  demarches = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demarche_list = list(demarches)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demarche_list[:]),
			'total': total,
		}

		return (
			demarche_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DemarcheEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demarche = self.factory.model_to_entity(model)
		return demarche
	
	def save(self, demarche: DemarcheEntity) -> DemarcheEntity:
		model = self.model()
		
		model.family_id = demarche.family_id or model.family_id
		model.parentDemarche_id = demarche.parentDemarche_id or model.parentDemarche_id
		model.code = demarche.code or model.code
		model.title = demarche.title or model.title
		model.price = demarche.price or model.price
		model.description = demarche.description or model.description
		model.fileform = demarche.fileform or model.fileform
		
		self.session.add(model)
		self.session.commit()

		demarche = self.factory.model_to_entity(model)

		return demarche

	def update(self, id: int, demarche: DemarcheEntity) -> DemarcheEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return demarche
		
		model.family_id = demarche.family_id or model.family_id
		model.parentDemarche_id = demarche.parentDemarche_id or model.parentDemarche_id
		model.code = demarche.code or model.code
		model.title = demarche.title or model.title
		model.price = demarche.price or model.price
		model.description = demarche.description or model.description
		model.fileform = demarche.fileform or model.fileform
		
		self.session.commit()

		demarche = self.factory.model_to_entity(model)

		return demarche

	def delete(self, id: int) -> DemarcheEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		demarche = self.factory.model_to_entity(model)

		if model is None: return demarche

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return demarche