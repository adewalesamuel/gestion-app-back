from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.task import Task
from .abstraction import ITaskFactory, ITaskRepository
from .entity import TaskEntity

class TaskRepository(ITaskRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ITaskFactory
	):
		self.model = Task
		self.session = session
		self.factory = factory

	def get_all(self) -> List[TaskEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		tasks = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(tasks)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[TaskEntity], dict[str, Any]]:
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
		tasks =  tasks = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		task_list = list(tasks)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(task_list[:]),
			'total': total,
		}

		return (
			task_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> TaskEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		task = self.factory.model_to_entity(model)
		return task
	
	def save(self, task: TaskEntity) -> TaskEntity:
		model = self.model()
		
		model.task_id = task.task_id or model.task_id
		model.name = task.name or model.name
		
		self.session.add(model)
		self.session.commit()

		task = self.factory.model_to_entity(model)

		return task

	def update(self, id: int, task: TaskEntity) -> TaskEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return task
		
		model.task_id = task.task_id or model.task_id
		model.name = task.name or model.name
		
		self.session.commit()

		task = self.factory.model_to_entity(model)

		return task

	def delete(self, id: int) -> TaskEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		task = self.factory.model_to_entity(model)

		if model is None: return task

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return task