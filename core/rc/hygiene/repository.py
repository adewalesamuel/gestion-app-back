from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.hygiene import Hygiene
from .abstraction import IHygieneFactory, IHygieneRepository
from .entity import HygieneEntity

class HygieneRepository(IHygieneRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IHygieneFactory
	):
		self.model = Hygiene
		self.session = session
		self.factory = factory

	def get_all(self) -> List[HygieneEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		hygienes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(hygienes)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[HygieneEntity], dict[str, Any]]:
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
		hygienes =  hygienes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		hygiene_list = list(hygienes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(hygiene_list[:]),
			'total': total,
		}

		return (
			hygiene_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> HygieneEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		hygiene = self.factory.model_to_entity(model)
		return hygiene
	
	def save(self, hygiene: HygieneEntity) -> HygieneEntity:
		model = self.model()
		
		model.nombreToilettes = hygiene.nombreToilettes or model.nombreToilettes
		model.systemeEauPotable = hygiene.systemeEauPotable or model.systemeEauPotable
		model.capaciteReservoirEau = hygiene.capaciteReservoirEau or model.capaciteReservoirEau
		model.systemeEauxUsees = hygiene.systemeEauxUsees or model.systemeEauxUsees
		model.systemeVentilation = hygiene.systemeVentilation or model.systemeVentilation
		
		self.session.add(model)
		self.session.commit()

		hygiene = self.factory.model_to_entity(model)

		return hygiene

	def update(self, id: int, hygiene: HygieneEntity) -> HygieneEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return hygiene
		
		model.nombreToilettes = hygiene.nombreToilettes or model.nombreToilettes
		model.systemeEauPotable = hygiene.systemeEauPotable or model.systemeEauPotable
		model.capaciteReservoirEau = hygiene.capaciteReservoirEau or model.capaciteReservoirEau
		model.systemeEauxUsees = hygiene.systemeEauxUsees or model.systemeEauxUsees
		model.systemeVentilation = hygiene.systemeVentilation or model.systemeVentilation
		
		self.session.commit()

		hygiene = self.factory.model_to_entity(model)

		return hygiene

	def delete(self, id: int) -> HygieneEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		hygiene = self.factory.model_to_entity(model)

		if model is None: return hygiene

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return hygiene