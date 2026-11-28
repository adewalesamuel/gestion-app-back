from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.eleve import Eleve
from .abstraction import IEleveFactory, IEleveRepository
from .entity import EleveEntity

class EleveRepository(IEleveRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IEleveFactory
	):
		self.model = Eleve
		self.session = session
		self.factory = factory

	def get_all(self) -> List[EleveEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		eleves = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(eleves)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EleveEntity], dict[str, Any]]:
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
		eleves =  eleves = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		eleve_list = list(eleves)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(eleve_list[:]),
			'total': total,
		}

		return (
			eleve_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> EleveEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		eleve = self.factory.model_to_entity(model)
		return eleve
	
	def save(self, eleve: EleveEntity) -> EleveEntity:
		model = self.model()
		
		model.client_id = eleve.client_id or model.client_id
		model.nom = eleve.nom or model.nom
		model.date_naissance = eleve.date_naissance or model.date_naissance
		model.genre = eleve.genre or model.genre
		
		self.session.add(model)
		self.session.commit()

		eleve = self.factory.model_to_entity(model)

		return eleve

	def update(self, id: int, eleve: EleveEntity) -> EleveEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return eleve
		
		model.client_id = eleve.client_id or model.client_id
		model.nom = eleve.nom or model.nom
		model.date_naissance = eleve.date_naissance or model.date_naissance
		model.genre = eleve.genre or model.genre
		
		self.session.commit()

		eleve = self.factory.model_to_entity(model)

		return eleve

	def delete(self, id: int) -> EleveEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		eleve = self.factory.model_to_entity(model)

		if model is None: return eleve

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return eleve