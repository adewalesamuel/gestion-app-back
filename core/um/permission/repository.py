from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.permission import Permission
from .abstraction import IPermissionFactory, IPermissionRepository
from .entity import PermissionEntity

class PermissionRepository(IPermissionRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPermissionFactory
	):
		self.model = Permission
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PermissionEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		permissions = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(permissions)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PermissionEntity], dict[str, Any]]:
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
		permissions =  permissions = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		permission_list = list(permissions)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(permission_list[:]),
			'total': total,
		}

		return (
			permission_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PermissionEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		permission = self.factory.model_to_entity(model)
		return permission
	
	def save(self, permission: PermissionEntity) -> PermissionEntity:
		model = self.model()
		
		model.name = permission.name or model.name
		model.description = permission.description or model.description
		
		self.session.add(model)
		self.session.commit()

		permission = self.factory.model_to_entity(model)

		return permission

	def update(self, id: int, permission: PermissionEntity) -> PermissionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return permission
		
		model.name = permission.name or model.name
		model.description = permission.description or model.description
		
		self.session.commit()

		permission = self.factory.model_to_entity(model)

		return permission

	def delete(self, id: int) -> PermissionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		permission = self.factory.model_to_entity(model)

		if model is None: return permission

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return permission