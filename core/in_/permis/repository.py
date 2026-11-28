from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.permis import Permis
from .abstraction import IPermisFactory, IPermisRepository
from .entity import PermisEntity

class PermisRepository(IPermisRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPermisFactory
	):
		self.model = Permis
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PermisEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(permiss)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermisEntity], dict[str, Any]]:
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
		permiss =  permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		permis_list = list(permiss)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(permis_list[:]),
			'total': total,
		}

		return (
			permis_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PermisEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		permis = self.factory.model_to_entity(model)
		return permis
	
	def save(self, permis: PermisEntity) -> PermisEntity:
		model = self.model()
		
		model.dossier_permis_id = permis.dossier_permis_id or model.dossier_permis_id
		model.examen_id = permis.examen_id or model.examen_id
		model.type = permis.type or model.type
		model.date_delivrance = permis.date_delivrance or model.date_delivrance
		model.date_expiration = permis.date_expiration or model.date_expiration
		model.statut = permis.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		permis = self.factory.model_to_entity(model)

		return permis

	def update(self, id: int, permis: PermisEntity) -> PermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return permis
		
		model.dossier_permis_id = permis.dossier_permis_id or model.dossier_permis_id
		model.examen_id = permis.examen_id or model.examen_id
		model.type = permis.type or model.type
		model.date_delivrance = permis.date_delivrance or model.date_delivrance
		model.date_expiration = permis.date_expiration or model.date_expiration
		model.statut = permis.statut or model.statut
		
		self.session.commit()

		permis = self.factory.model_to_entity(model)

		return permis

	def delete(self, id: int) -> PermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		permis = self.factory.model_to_entity(model)

		if model is None: return permis

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return permis