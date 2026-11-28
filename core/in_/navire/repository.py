from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.navire import Navire
from .abstraction import INavireFactory, INavireRepository
from .entity import NavireEntity

class NavireRepository(INavireRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: INavireFactory
	):
		self.model = Navire
		self.session = session
		self.factory = factory

	def get_all(self) -> List[NavireEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		navires = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(navires)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavireEntity], dict[str, Any]]:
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
		navires =  navires = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		navire_list = list(navires)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(navire_list[:]),
			'total': total,
		}

		return (
			navire_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> NavireEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		navire = self.factory.model_to_entity(model)
		return navire
	
	def save(self, navire: NavireEntity) -> NavireEntity:
		model = self.model()
		
		model.client_id = navire.client_id or model.client_id
		model.nom = navire.nom or model.nom
		model.pavilion = navire.pavilion or model.pavilion
		model.type = navire.type or model.type
		model.imo = navire.imo or model.imo
		
		self.session.add(model)
		self.session.commit()

		navire = self.factory.model_to_entity(model)

		return navire

	def update(self, id: int, navire: NavireEntity) -> NavireEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return navire
		
		model.client_id = navire.client_id or model.client_id
		model.nom = navire.nom or model.nom
		model.pavilion = navire.pavilion or model.pavilion
		model.type = navire.type or model.type
		model.imo = navire.imo or model.imo
		
		self.session.commit()

		navire = self.factory.model_to_entity(model)

		return navire

	def delete(self, id: int) -> NavireEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		navire = self.factory.model_to_entity(model)

		if model is None: return navire

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return navire