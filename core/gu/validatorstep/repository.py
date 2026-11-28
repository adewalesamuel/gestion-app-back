from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.validatorstep import ValidatorStep
from .abstraction import IValidatorStepFactory, IValidatorStepRepository
from .entity import ValidatorStepEntity

class ValidatorStepRepository(IValidatorStepRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IValidatorStepFactory
	):
		self.model = ValidatorStep
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ValidatorStepEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		validatorsteps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(validatorsteps)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ValidatorStepEntity], dict[str, Any]]:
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
		validatorsteps =  validatorsteps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		validatorstep_list = list(validatorsteps)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(validatorstep_list[:]),
			'total': total,
		}

		return (
			validatorstep_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ValidatorStepEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		validatorstep = self.factory.model_to_entity(model)
		return validatorstep
	
	def save(self, validatorstep: ValidatorStepEntity) -> ValidatorStepEntity:
		model = self.model()
		
		model.demandestep_id = validatorstep.demandestep_id or model.demandestep_id
		model.profile = validatorstep.profile or model.profile
		model.status = validatorstep.status or model.status
		model.comment = validatorstep.comment or model.comment
		model.validation = validatorstep.validation or model.validation
		
		self.session.add(model)
		self.session.commit()

		validatorstep = self.factory.model_to_entity(model)

		return validatorstep

	def update(self, id: int, validatorstep: ValidatorStepEntity) -> ValidatorStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return validatorstep
		
		model.demandestep_id = validatorstep.demandestep_id or model.demandestep_id
		model.profile = validatorstep.profile or model.profile
		model.status = validatorstep.status or model.status
		model.comment = validatorstep.comment or model.comment
		model.validation = validatorstep.validation or model.validation
		
		self.session.commit()

		validatorstep = self.factory.model_to_entity(model)

		return validatorstep

	def delete(self, id: int) -> ValidatorStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		validatorstep = self.factory.model_to_entity(model)

		if model is None: return validatorstep

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return validatorstep