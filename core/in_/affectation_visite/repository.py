from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.affectation_visite import AffectationVisite
from .abstraction import IAffectationVisiteFactory, IAffectationVisiteRepository
from .entity import AffectationVisiteEntity

class AffectationVisiteRepository(IAffectationVisiteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAffectationVisiteFactory
	):
		self.model = AffectationVisite
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AffectationVisiteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		affectation_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(affectation_visites)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationVisiteEntity], dict[str, Any]]:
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
		affectation_visites =  affectation_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		affectation_visite_list = list(affectation_visites)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(affectation_visite_list[:]),
			'total': total,
		}

		return (
			affectation_visite_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AffectationVisiteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		affectation_visite = self.factory.model_to_entity(model)
		return affectation_visite
	
	def save(self, affectation_visite: AffectationVisiteEntity) -> AffectationVisiteEntity:
		model = self.model()
		
		model.visite_id = affectation_visite.visite_id or model.visite_id
		model.utilisateur_id = affectation_visite.utilisateur_id or model.utilisateur_id
		model.role = affectation_visite.role or model.role
		
		self.session.add(model)
		self.session.commit()

		affectation_visite = self.factory.model_to_entity(model)

		return affectation_visite

	def update(self, id: int, affectation_visite: AffectationVisiteEntity) -> AffectationVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return affectation_visite
		
		model.visite_id = affectation_visite.visite_id or model.visite_id
		model.utilisateur_id = affectation_visite.utilisateur_id or model.utilisateur_id
		model.role = affectation_visite.role or model.role
		
		self.session.commit()

		affectation_visite = self.factory.model_to_entity(model)

		return affectation_visite

	def delete(self, id: int) -> AffectationVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		affectation_visite = self.factory.model_to_entity(model)

		if model is None: return affectation_visite

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return affectation_visite