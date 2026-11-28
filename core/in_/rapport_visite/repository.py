from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.rapport_visite import RapportVisite
from .abstraction import IRapportVisiteFactory, IRapportVisiteRepository
from .entity import RapportVisiteEntity

class RapportVisiteRepository(IRapportVisiteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IRapportVisiteFactory
	):
		self.model = RapportVisite
		self.session = session
		self.factory = factory

	def get_all(self) -> List[RapportVisiteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		rapport_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(rapport_visites)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RapportVisiteEntity], dict[str, Any]]:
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
		rapport_visites =  rapport_visites = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		rapport_visite_list = list(rapport_visites)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(rapport_visite_list[:]),
			'total': total,
		}

		return (
			rapport_visite_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> RapportVisiteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		rapport_visite = self.factory.model_to_entity(model)
		return rapport_visite
	
	def save(self, rapport_visite: RapportVisiteEntity) -> RapportVisiteEntity:
		model = self.model()
		
		model.visite_id = rapport_visite.visite_id or model.visite_id
		model.utilisateur_id = rapport_visite.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_visite.date_rapport or model.date_rapport
		model.observations = rapport_visite.observations or model.observations
		model.url_document = rapport_visite.url_document or model.url_document
		
		self.session.add(model)
		self.session.commit()

		rapport_visite = self.factory.model_to_entity(model)

		return rapport_visite

	def update(self, id: int, rapport_visite: RapportVisiteEntity) -> RapportVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return rapport_visite
		
		model.visite_id = rapport_visite.visite_id or model.visite_id
		model.utilisateur_id = rapport_visite.utilisateur_id or model.utilisateur_id
		model.date_rapport = rapport_visite.date_rapport or model.date_rapport
		model.observations = rapport_visite.observations or model.observations
		model.url_document = rapport_visite.url_document or model.url_document
		
		self.session.commit()

		rapport_visite = self.factory.model_to_entity(model)

		return rapport_visite

	def delete(self, id: int) -> RapportVisiteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		rapport_visite = self.factory.model_to_entity(model)

		if model is None: return rapport_visite

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return rapport_visite