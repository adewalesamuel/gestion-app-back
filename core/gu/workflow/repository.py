from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.workflow import Workflow
from .abstraction import IWorkflowFactory, IWorkflowRepository
from .entity import WorkflowEntity

class WorkflowRepository(IWorkflowRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IWorkflowFactory
	):
		self.model = Workflow
		self.session = session
		self.factory = factory

	def get_all(self) -> List[WorkflowEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		workflows = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(workflows)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[WorkflowEntity], dict[str, Any]]:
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
		workflows =  workflows = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		workflow_list = list(workflows)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(workflow_list[:]),
			'total': total,
		}

		return (
			workflow_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> WorkflowEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		workflow = self.factory.model_to_entity(model)
		return workflow
	
	def save(self, workflow: WorkflowEntity) -> WorkflowEntity:
		model = self.model()
		
		model.workflow_type_id = workflow.workflow_type_id or model.workflow_type_id
		model.name = workflow.name or model.name
		model.applicationowner = workflow.applicationowner or model.applicationowner
		model.version = workflow.version or model.version
		model.isactive = workflow.isactive or model.isactive
		
		self.session.add(model)
		self.session.commit()

		workflow = self.factory.model_to_entity(model)

		return workflow

	def update(self, id: int, workflow: WorkflowEntity) -> WorkflowEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return workflow
		
		model.workflow_type_id = workflow.workflow_type_id or model.workflow_type_id
		model.name = workflow.name or model.name
		model.applicationowner = workflow.applicationowner or model.applicationowner
		model.version = workflow.version or model.version
		model.isactive = workflow.isactive or model.isactive
		
		self.session.commit()

		workflow = self.factory.model_to_entity(model)

		return workflow

	def delete(self, id: int) -> WorkflowEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		workflow = self.factory.model_to_entity(model)

		if model is None: return workflow

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return workflow