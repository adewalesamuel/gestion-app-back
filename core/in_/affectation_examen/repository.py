from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.affectation_examen import AffectationExamen
from .abstraction import IAffectationExamenFactory, IAffectationExamenRepository
from .entity import AffectationExamenEntity

class AffectationExamenRepository(IAffectationExamenRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAffectationExamenFactory
	):
		self.model = AffectationExamen
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AffectationExamenEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		affectation_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(affectation_examens)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationExamenEntity], dict[str, Any]]:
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
		affectation_examens =  affectation_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		affectation_examen_list = list(affectation_examens)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(affectation_examen_list[:]),
			'total': total,
		}

		return (
			affectation_examen_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AffectationExamenEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		affectation_examen = self.factory.model_to_entity(model)
		return affectation_examen
	
	def save(self, affectation_examen: AffectationExamenEntity) -> AffectationExamenEntity:
		model = self.model()
		
		model.examen_id = affectation_examen.examen_id or model.examen_id
		model.utilisateur_id = affectation_examen.utilisateur_id or model.utilisateur_id
		model.role = affectation_examen.role or model.role
		
		self.session.add(model)
		self.session.commit()

		affectation_examen = self.factory.model_to_entity(model)

		return affectation_examen

	def update(self, id: int, affectation_examen: AffectationExamenEntity) -> AffectationExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return affectation_examen
		
		model.examen_id = affectation_examen.examen_id or model.examen_id
		model.utilisateur_id = affectation_examen.utilisateur_id or model.utilisateur_id
		model.role = affectation_examen.role or model.role
		
		self.session.commit()

		affectation_examen = self.factory.model_to_entity(model)

		return affectation_examen

	def delete(self, id: int) -> AffectationExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		affectation_examen = self.factory.model_to_entity(model)

		if model is None: return affectation_examen

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return affectation_examen