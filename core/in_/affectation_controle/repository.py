from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.affectation_controle import AffectationControle
from .abstraction import IAffectationControleFactory, IAffectationControleRepository
from .entity import AffectationControleEntity

class AffectationControleRepository(IAffectationControleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAffectationControleFactory
	):
		self.model = AffectationControle
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AffectationControleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		affectation_controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(affectation_controles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AffectationControleEntity], dict[str, Any]]:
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
		affectation_controles =  affectation_controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		affectation_controle_list = list(affectation_controles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(affectation_controle_list[:]),
			'total': total,
		}

		return (
			affectation_controle_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AffectationControleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		affectation_controle = self.factory.model_to_entity(model)
		return affectation_controle
	
	def save(self, affectation_controle: AffectationControleEntity) -> AffectationControleEntity:
		model = self.model()
		
		model.controle_id = affectation_controle.controle_id or model.controle_id
		model.utilisateur_id = affectation_controle.utilisateur_id or model.utilisateur_id
		model.role = affectation_controle.role or model.role
		
		self.session.add(model)
		self.session.commit()

		affectation_controle = self.factory.model_to_entity(model)

		return affectation_controle

	def update(self, id: int, affectation_controle: AffectationControleEntity) -> AffectationControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return affectation_controle
		
		model.controle_id = affectation_controle.controle_id or model.controle_id
		model.utilisateur_id = affectation_controle.utilisateur_id or model.utilisateur_id
		model.role = affectation_controle.role or model.role
		
		self.session.commit()

		affectation_controle = self.factory.model_to_entity(model)

		return affectation_controle

	def delete(self, id: int) -> AffectationControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		affectation_controle = self.factory.model_to_entity(model)

		if model is None: return affectation_controle

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return affectation_controle