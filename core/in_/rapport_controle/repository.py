from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.rapport_controle import RapportControle
from .abstraction import IRapportControleFactory, IRapportControleRepository
from .entity import RapportControleEntity

class RapportControleRepository(IRapportControleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IRapportControleFactory
	):
		self.model = RapportControle
		self.session = session
		self.factory = factory

	def get_all(self) -> List[RapportControleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		rapport_controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(rapport_controles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportControleEntity], dict[str, Any]]:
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
		rapport_controles =  rapport_controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		rapport_controle_list = list(rapport_controles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(rapport_controle_list[:]),
			'total': total,
		}

		return (
			rapport_controle_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> RapportControleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		rapport_controle = self.factory.model_to_entity(model)
		return rapport_controle
	
	def save(self, rapport_controle: RapportControleEntity) -> RapportControleEntity:
		model = self.model()
		
		model.controle_id = rapport_controle.controle_id or model.controle_id
		model.utilisateur_id = rapport_controle.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_controle.date_rapport or model.date_rapport
		model.observations = rapport_controle.observations or model.observations
		model.url_document = rapport_controle.url_document or model.url_document
		
		self.session.add(model)
		self.session.commit()

		rapport_controle = self.factory.model_to_entity(model)

		return rapport_controle

	def update(self, id: int, rapport_controle: RapportControleEntity) -> RapportControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return rapport_controle
		
		model.controle_id = rapport_controle.controle_id or model.controle_id
		model.utilisateur_id = rapport_controle.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_controle.date_rapport or model.date_rapport
		model.observations = rapport_controle.observations or model.observations
		model.url_document = rapport_controle.url_document or model.url_document
		
		self.session.commit()

		rapport_controle = self.factory.model_to_entity(model)

		return rapport_controle

	def delete(self, id: int) -> RapportControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		rapport_controle = self.factory.model_to_entity(model)

		if model is None: return rapport_controle

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return rapport_controle