from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.demande_permis import DemandePermis
from .abstraction import IDemandePermisFactory, IDemandePermisRepository
from .entity import DemandePermisEntity

class DemandePermisRepository(IDemandePermisRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDemandePermisFactory
	):
		self.model = DemandePermis
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DemandePermisEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		demande_permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demande_permiss)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandePermisEntity], dict[str, Any]]:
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
		demande_permiss =  demande_permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demande_permis_list = list(demande_permiss)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demande_permis_list[:]),
			'total': total,
		}

		return (
			demande_permis_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DemandePermisEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demande_permis = self.factory.model_to_entity(model)
		return demande_permis
	
	def save(self, demande_permis: DemandePermisEntity) -> DemandePermisEntity:
		model = self.model()
		
		model.client_id = demande_permis.client_id or model.client_id
		model.date_demande = demande_permis.date_demande or model.date_demande
		model.statut = demande_permis.statut or model.statut
		model.motif = demande_permis.motif or model.motif
		
		self.session.add(model)
		self.session.commit()

		demande_permis = self.factory.model_to_entity(model)

		return demande_permis

	def update(self, id: int, demande_permis: DemandePermisEntity) -> DemandePermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return demande_permis
		
		model.client_id = demande_permis.client_id or model.client_id
		model.date_demande = demande_permis.date_demande or model.date_demande
		model.statut = demande_permis.statut or model.statut
		model.motif = demande_permis.motif or model.motif
		
		self.session.commit()

		demande_permis = self.factory.model_to_entity(model)

		return demande_permis

	def delete(self, id: int) -> DemandePermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		demande_permis = self.factory.model_to_entity(model)

		if model is None: return demande_permis

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return demande_permis