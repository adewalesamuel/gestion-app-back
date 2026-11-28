from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.rapport_examen import RapportExamen
from .abstraction import IRapportExamenFactory, IRapportExamenRepository
from .entity import RapportExamenEntity

class RapportExamenRepository(IRapportExamenRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IRapportExamenFactory
	):
		self.model = RapportExamen
		self.session = session
		self.factory = factory

	def get_all(self) -> List[RapportExamenEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		rapport_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(rapport_examens)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportExamenEntity], dict[str, Any]]:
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
		rapport_examens =  rapport_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		rapport_examen_list = list(rapport_examens)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(rapport_examen_list[:]),
			'total': total,
		}

		return (
			rapport_examen_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> RapportExamenEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		rapport_examen = self.factory.model_to_entity(model)
		return rapport_examen
	
	def save(self, rapport_examen: RapportExamenEntity) -> RapportExamenEntity:
		model = self.model()
		
		model.examen_id = rapport_examen.examen_id or model.examen_id
		model.utilisateur_id = rapport_examen.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_examen.date_rapport or model.date_rapport
		model.url_document = rapport_examen.url_document or model.url_document
		
		self.session.add(model)
		self.session.commit()

		rapport_examen = self.factory.model_to_entity(model)

		return rapport_examen

	def update(self, id: int, rapport_examen: RapportExamenEntity) -> RapportExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return rapport_examen
		
		model.examen_id = rapport_examen.examen_id or model.examen_id
		model.utilisateur_id = rapport_examen.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_examen.date_rapport or model.date_rapport
		model.url_document = rapport_examen.url_document or model.url_document
		
		self.session.commit()

		rapport_examen = self.factory.model_to_entity(model)

		return rapport_examen

	def delete(self, id: int) -> RapportExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		rapport_examen = self.factory.model_to_entity(model)

		if model is None: return rapport_examen

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return rapport_examen