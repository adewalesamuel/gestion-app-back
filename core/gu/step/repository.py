from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.step import Step
from .abstraction import IStepFactory, IStepRepository
from .entity import StepEntity

class StepRepository(IStepRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IStepFactory
	):
		self.model = Step
		self.session = session
		self.factory = factory

	def get_all(self) -> List[StepEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		steps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(steps)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[StepEntity], dict[str, Any]]:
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
		steps =  steps = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		step_list = list(steps)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(step_list[:]),
			'total': total,
		}

		return (
			step_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> StepEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		step = self.factory.model_to_entity(model)
		return step
	
	def save(self, step: StepEntity) -> StepEntity:
		model = self.model()
		
		model.name = step.name or model.name
		model.position = step.position or model.position
		model.step_id = step.step_id or model.step_id
		model.workflow_id = step.workflow_id or model.workflow_id
		
		self.session.add(model)
		self.session.commit()

		step = self.factory.model_to_entity(model)

		return step

	def update(self, id: int, step: StepEntity) -> StepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return step
		
		model.name = step.name or model.name
		model.position = step.position or model.position
		model.step_id = step.step_id or model.step_id
		model.workflow_id = step.workflow_id or model.workflow_id
		
		self.session.commit()

		step = self.factory.model_to_entity(model)

		return step

	def delete(self, id: int) -> StepEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		step = self.factory.model_to_entity(model)

		if model is None: return step

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return step