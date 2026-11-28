from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.workflow_type import WorkflowType
from .abstraction import IWorkflowTypeFactory, IWorkflowTypeRepository
from .entity import WorkflowTypeEntity

class WorkflowTypeRepository(IWorkflowTypeRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IWorkflowTypeFactory
	):
		self.model = WorkflowType
		self.session = session
		self.factory = factory

	def get_all(self) -> List[WorkflowTypeEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		workflow_types = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(workflow_types)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowTypeEntity], dict[str, Any]]:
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
		workflow_types =  workflow_types = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		workflow_type_list = list(workflow_types)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(workflow_type_list[:]),
			'total': total,
		}

		return (
			workflow_type_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> WorkflowTypeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		workflow_type = self.factory.model_to_entity(model)
		return workflow_type
	
	def save(self, workflow_type: WorkflowTypeEntity) -> WorkflowTypeEntity:
		model = self.model()
		
		model.name = workflow_type.name or model.name
		model.code = workflow_type.code or model.code
		
		self.session.add(model)
		self.session.commit()

		workflow_type = self.factory.model_to_entity(model)

		return workflow_type

	def update(self, id: int, workflow_type: WorkflowTypeEntity) -> WorkflowTypeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return workflow_type
		
		model.name = workflow_type.name or model.name
		model.code = workflow_type.code or model.code
		
		self.session.commit()

		workflow_type = self.factory.model_to_entity(model)

		return workflow_type

	def delete(self, id: int) -> WorkflowTypeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		workflow_type = self.factory.model_to_entity(model)

		if model is None: return workflow_type

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return workflow_type