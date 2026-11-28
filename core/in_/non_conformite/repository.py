from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.non_conformite import NonConformite
from .abstraction import INonConformiteFactory, INonConformiteRepository
from .entity import NonConformiteEntity

class NonConformiteRepository(INonConformiteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: INonConformiteFactory
	):
		self.model = NonConformite
		self.session = session
		self.factory = factory

	def get_all(self) -> List[NonConformiteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		non_conformites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(non_conformites)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NonConformiteEntity], dict[str, Any]]:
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
		non_conformites =  non_conformites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		non_conformite_list = list(non_conformites)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(non_conformite_list[:]),
			'total': total,
		}

		return (
			non_conformite_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> NonConformiteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		non_conformite = self.factory.model_to_entity(model)
		return non_conformite
	
	def save(self, non_conformite: NonConformiteEntity) -> NonConformiteEntity:
		model = self.model()
		
		model.rapport_visite_id = non_conformite.rapport_visite_id or model.rapport_visite_id
		model.description = non_conformite.description or model.description
		model.gravite = non_conformite.gravite or model.gravite
		model.mesure_corretive = non_conformite.mesure_corretive or model.mesure_corretive
		model.statut = non_conformite.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		non_conformite = self.factory.model_to_entity(model)

		return non_conformite

	def update(self, id: int, non_conformite: NonConformiteEntity) -> NonConformiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return non_conformite
		
		model.rapport_visite_id = non_conformite.rapport_visite_id or model.rapport_visite_id
		model.description = non_conformite.description or model.description
		model.gravite = non_conformite.gravite or model.gravite
		model.mesure_corretive = non_conformite.mesure_corretive or model.mesure_corretive
		model.statut = non_conformite.statut or model.statut
		
		self.session.commit()

		non_conformite = self.factory.model_to_entity(model)

		return non_conformite

	def delete(self, id: int) -> NonConformiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		non_conformite = self.factory.model_to_entity(model)

		if model is None: return non_conformite

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return non_conformite