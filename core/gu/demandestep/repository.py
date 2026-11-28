from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.demandestep import DemandeStep
from .abstraction import IDemandeStepFactory, IDemandeStepRepository
from .entity import DemandeStepEntity

class DemandeStepRepository(IDemandeStepRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDemandeStepFactory
	):
		self.model = DemandeStep
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DemandeStepEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		demandesteps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demandesteps)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeStepEntity], dict[str, Any]]:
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
		demandesteps =  demandesteps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demandestep_list = list(demandesteps)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demandestep_list[:]),
			'total': total,
		}

		return (
			demandestep_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DemandeStepEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demandestep = self.factory.model_to_entity(model)
		return demandestep
	
	def save(self, demandestep: DemandeStepEntity) -> DemandeStepEntity:
		model = self.model()
		
		model.demande_id = demandestep.demande_id or model.demande_id
		model.title = demandestep.title or model.title
		model.position = demandestep.position or model.position
		model.comment = demandestep.comment or model.comment
		model.active = demandestep.active or model.active
		model.status = demandestep.status or model.status
		model.endDate = demandestep.endDate or model.endDate
		model.conditionValidation = demandestep.conditionValidation or model.conditionValidation
		model.isOrderRecette = demandestep.isOrderRecette or model.isOrderRecette
		model.isOrderRecettePayment = demandestep.isOrderRecettePayment or model.isOrderRecettePayment
		
		self.session.add(model)
		self.session.commit()

		demandestep = self.factory.model_to_entity(model)

		return demandestep

	def update(self, id: int, demandestep: DemandeStepEntity) -> DemandeStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return demandestep
		
		model.demande_id = demandestep.demande_id or model.demande_id
		model.title = demandestep.title or model.title
		model.position = demandestep.position or model.position
		model.comment = demandestep.comment or model.comment
		model.active = demandestep.active or model.active
		model.status = demandestep.status or model.status
		model.endDate = demandestep.endDate or model.endDate
		model.conditionValidation = demandestep.conditionValidation or model.conditionValidation
		model.isOrderRecette = demandestep.isOrderRecette or model.isOrderRecette
		model.isOrderRecettePayment = demandestep.isOrderRecettePayment or model.isOrderRecettePayment
		
		self.session.commit()

		demandestep = self.factory.model_to_entity(model)

		return demandestep

	def delete(self, id: int) -> DemandeStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		demandestep = self.factory.model_to_entity(model)

		if model is None: return demandestep

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return demandestep