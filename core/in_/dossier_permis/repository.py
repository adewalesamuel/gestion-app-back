from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.dossier_permis import DossierPermis
from .abstraction import IDossierPermisFactory, IDossierPermisRepository
from .entity import DossierPermisEntity

class DossierPermisRepository(IDossierPermisRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDossierPermisFactory
	):
		self.model = DossierPermis
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DossierPermisEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		dossier_permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(dossier_permiss)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DossierPermisEntity], dict[str, Any]]:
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
		dossier_permiss =  dossier_permiss = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		dossier_permis_list = list(dossier_permiss)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(dossier_permis_list[:]),
			'total': total,
		}

		return (
			dossier_permis_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DossierPermisEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		dossier_permis = self.factory.model_to_entity(model)
		return dossier_permis
	
	def save(self, dossier_permis: DossierPermisEntity) -> DossierPermisEntity:
		model = self.model()
		
		model.demande_permis_id = dossier_permis.demande_permis_id or model.demande_permis_id
		model.eleve_id = dossier_permis.eleve_id or model.eleve_id
		model.statut = dossier_permis.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		dossier_permis = self.factory.model_to_entity(model)

		return dossier_permis

	def update(self, id: int, dossier_permis: DossierPermisEntity) -> DossierPermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return dossier_permis
		
		model.demande_permis_id = dossier_permis.demande_permis_id or model.demande_permis_id
		model.eleve_id = dossier_permis.eleve_id or model.eleve_id
		model.statut = dossier_permis.statut or model.statut
		
		self.session.commit()

		dossier_permis = self.factory.model_to_entity(model)

		return dossier_permis

	def delete(self, id: int) -> DossierPermisEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		dossier_permis = self.factory.model_to_entity(model)

		if model is None: return dossier_permis

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return dossier_permis