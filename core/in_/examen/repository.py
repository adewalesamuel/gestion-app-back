from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.examen import Examen
from .abstraction import IExamenFactory, IExamenRepository
from .entity import ExamenEntity

class ExamenRepository(IExamenRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IExamenFactory
	):
		self.model = Examen
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ExamenEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(examens)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ExamenEntity], dict[str, Any]]:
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
		examens =  examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		examen_list = list(examens)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(examen_list[:]),
			'total': total,
		}

		return (
			examen_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ExamenEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		examen = self.factory.model_to_entity(model)
		return examen
	
	def save(self, examen: ExamenEntity) -> ExamenEntity:
		model = self.model()
		
		model.demande_permis_id = examen.demande_permis_id or model.demande_permis_id
		model.type = examen.type or model.type
		model.date_examen = examen.date_examen or model.date_examen
		model.lieu = examen.lieu or model.lieu
		model.statut = examen.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		examen = self.factory.model_to_entity(model)

		return examen

	def update(self, id: int, examen: ExamenEntity) -> ExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return examen
		
		model.demande_permis_id = examen.demande_permis_id or model.demande_permis_id
		model.type = examen.type or model.type
		model.date_examen = examen.date_examen or model.date_examen
		model.lieu = examen.lieu or model.lieu
		model.statut = examen.statut or model.statut
		
		self.session.commit()

		examen = self.factory.model_to_entity(model)

		return examen

	def delete(self, id: int) -> ExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		examen = self.factory.model_to_entity(model)

		if model is None: return examen

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return examen