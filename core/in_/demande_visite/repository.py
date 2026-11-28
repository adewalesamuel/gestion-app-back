from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.demande_visite import DemandeVisite
from .abstraction import IDemandeVisiteFactory, IDemandeVisiteRepository
from .entity import DemandeVisiteEntity

class DemandeVisiteRepository(IDemandeVisiteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDemandeVisiteFactory
	):
		self.model = DemandeVisite
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DemandeVisiteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		demande_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demande_visites)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeVisiteEntity], dict[str, Any]]:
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
		demande_visites =  demande_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demande_visite_list = list(demande_visites)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demande_visite_list[:]),
			'total': total,
		}

		return (
			demande_visite_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DemandeVisiteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demande_visite = self.factory.model_to_entity(model)
		return demande_visite
	
	def save(self, demande_visite: DemandeVisiteEntity) -> DemandeVisiteEntity:
		model = self.model()
		
		model.client_id = demande_visite.client_id or model.client_id
		model.navire_id = demande_visite.navire_id or model.navire_id
		model.date_demande = demande_visite.date_demande or model.date_demande
		model.statut = demande_visite.statut or model.statut
		model.motif = demande_visite.motif or model.motif
		
		self.session.add(model)
		self.session.commit()

		demande_visite = self.factory.model_to_entity(model)

		return demande_visite

	def update(self, id: int, demande_visite: DemandeVisiteEntity) -> DemandeVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return demande_visite
		
		model.client_id = demande_visite.client_id or model.client_id
		model.navire_id = demande_visite.navire_id or model.navire_id
		model.date_demande = demande_visite.date_demande or model.date_demande
		model.statut = demande_visite.statut or model.statut
		model.motif = demande_visite.motif or model.motif
		
		self.session.commit()

		demande_visite = self.factory.model_to_entity(model)

		return demande_visite

	def delete(self, id: int) -> DemandeVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		demande_visite = self.factory.model_to_entity(model)

		if model is None: return demande_visite

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return demande_visite