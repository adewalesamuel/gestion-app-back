from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.controle import Controle
from .abstraction import IControleFactory, IControleRepository
from .entity import ControleEntity

class ControleRepository(IControleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IControleFactory
	):
		self.model = Controle
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ControleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(controles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ControleEntity], dict[str, Any]]:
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
		controles =  controles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		controle_list = list(controles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(controle_list[:]),
			'total': total,
		}

		return (
			controle_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ControleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		controle = self.factory.model_to_entity(model)
		return controle
	
	def save(self, controle: ControleEntity) -> ControleEntity:
		model = self.model()
		
		model.navire_id = controle.navire_id or model.navire_id
		model.date_controle = controle.date_controle or model.date_controle
		model.statut = controle.statut or model.statut
		model.motif = controle.motif or model.motif
		
		self.session.add(model)
		self.session.commit()

		controle = self.factory.model_to_entity(model)

		return controle

	def update(self, id: int, controle: ControleEntity) -> ControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return controle
		
		model.navire_id = controle.navire_id or model.navire_id
		model.date_controle = controle.date_controle or model.date_controle
		model.statut = controle.statut or model.statut
		model.motif = controle.motif or model.motif
		
		self.session.commit()

		controle = self.factory.model_to_entity(model)

		return controle

	def delete(self, id: int) -> ControleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		controle = self.factory.model_to_entity(model)

		if model is None: return controle

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return controle