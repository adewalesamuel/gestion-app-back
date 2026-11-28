from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.visite import Visite
from .abstraction import IVisiteFactory, IVisiteRepository
from .entity import VisiteEntity

class VisiteRepository(IVisiteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IVisiteFactory
	):
		self.model = Visite
		self.session = session
		self.factory = factory

	def get_all(self) -> List[VisiteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(visites)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[VisiteEntity], dict[str, Any]]:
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
		visites =  visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		visite_list = list(visites)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(visite_list[:]),
			'total': total,
		}

		return (
			visite_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> VisiteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		visite = self.factory.model_to_entity(model)
		return visite
	
	def save(self, visite: VisiteEntity) -> VisiteEntity:
		model = self.model()
		
		model.demande_visite_id = visite.demande_visite_id or model.demande_visite_id
		model.navire_id = visite.navire_id or model.navire_id
		model.date_visite = visite.date_visite or model.date_visite
		model.statut = visite.statut or model.statut
		model.motif = visite.motif or model.motif
		
		self.session.add(model)
		self.session.commit()

		visite = self.factory.model_to_entity(model)

		return visite

	def update(self, id: int, visite: VisiteEntity) -> VisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return visite
		
		model.demande_visite_id = visite.demande_visite_id or model.demande_visite_id
		model.navire_id = visite.navire_id or model.navire_id
		model.date_visite = visite.date_visite or model.date_visite
		model.statut = visite.statut or model.statut
		model.motif = visite.motif or model.motif
		
		self.session.commit()

		visite = self.factory.model_to_entity(model)

		return visite

	def delete(self, id: int) -> VisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		visite = self.factory.model_to_entity(model)

		if model is None: return visite

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return visite