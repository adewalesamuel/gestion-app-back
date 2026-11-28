from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.condition_validation_step import ConditionValidationStep
from .abstraction import IConditionValidationStepFactory, IConditionValidationStepRepository
from .entity import ConditionValidationStepEntity

class ConditionValidationStepRepository(IConditionValidationStepRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IConditionValidationStepFactory
	):
		self.model = ConditionValidationStep
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ConditionValidationStepEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		condition_validation_steps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(condition_validation_steps)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConditionValidationStepEntity], dict[str, Any]]:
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
		condition_validation_steps =  condition_validation_steps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		condition_validation_step_list = list(condition_validation_steps)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(condition_validation_step_list[:]),
			'total': total,
		}

		return (
			condition_validation_step_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ConditionValidationStepEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		condition_validation_step = self.factory.model_to_entity(model)
		return condition_validation_step
	
	def save(self, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStepEntity:
		model = self.model()
		
		model.step_id = condition_validation_step.step_id or model.step_id
		model.condition_validation_step_id = condition_validation_step.condition_validation_step_id or model.condition_validation_step_id
		model.name = condition_validation_step.name or model.name
		model.conditionvalidation = condition_validation_step.conditionvalidation or model.conditionvalidation
		
		self.session.add(model)
		self.session.commit()

		condition_validation_step = self.factory.model_to_entity(model)

		return condition_validation_step

	def update(self, id: int, condition_validation_step: ConditionValidationStepEntity) -> ConditionValidationStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return condition_validation_step
		
		model.step_id = condition_validation_step.step_id or model.step_id
		model.condition_validation_step_id = condition_validation_step.condition_validation_step_id or model.condition_validation_step_id
		model.name = condition_validation_step.name or model.name
		model.conditionvalidation = condition_validation_step.conditionvalidation or model.conditionvalidation
		
		self.session.commit()

		condition_validation_step = self.factory.model_to_entity(model)

		return condition_validation_step

	def delete(self, id: int) -> ConditionValidationStepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		condition_validation_step = self.factory.model_to_entity(model)

		if model is None: return condition_validation_step

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return condition_validation_step