from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.account_role import AccountRole
from .abstraction import IAccountRoleFactory, IAccountRoleRepository
from .entity import AccountRoleEntity

class AccountRoleRepository(IAccountRoleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAccountRoleFactory
	):
		self.model = AccountRole
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AccountRoleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		account_roles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(account_roles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]:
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
		account_roles =  account_roles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		account_role_list = list(account_roles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(account_role_list[:]),
			'total': total,
		}

		return (
			account_role_list, 
			meta_data
		)
		
	def get_all_by_user_id(self, user_id: int) -> List[AccountRoleEntity]:
		models = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
			.order_by(self.model.created_at.desc())
			.all()
		)
		account_roles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(account_roles)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AccountRoleEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		account_roles =  account_roles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		account_role_list = list(account_roles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(account_role_list[:]),
			'total': total,
		}

		return (
			account_role_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AccountRoleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		account_role = self.factory.model_to_entity(model)
		return account_role
	
	def get_by_user_id(
		self, id: int, user_id: int
	) -> AccountRoleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		account_role = self.factory.model_to_entity(model)
		return account_role
	
	def save(self, account_role: AccountRoleEntity) -> AccountRoleEntity:
		model = self.model()
		
		model.user_id = account_role.user_id or model.user_id
		model.role = account_role.role or model.role
		
		self.session.add(model)
		self.session.commit()

		account_role = self.factory.model_to_entity(model)

		return account_role

	def update(self, id: int, account_role: AccountRoleEntity) -> AccountRoleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return account_role
		
		model.user_id = account_role.user_id or model.user_id
		model.role = account_role.role or model.role
		
		self.session.commit()

		account_role = self.factory.model_to_entity(model)

		return account_role

	def delete(self, id: int) -> AccountRoleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		account_role = self.factory.model_to_entity(model)

		if model is None: return account_role

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return account_role