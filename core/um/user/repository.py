from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.user import User
from .abstraction import IUserFactory, IUserRepository
from .entity import UserEntity

class UserRepository(IUserRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IUserFactory
	):
		self.model = User
		self.session = session
		self.factory = factory

	def get_all(self) -> List[UserEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		users = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(users)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UserEntity], dict[str, Any]]:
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
		users =  users = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		user_list = list(users)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(user_list[:]),
			'total': total,
		}

		return (
			user_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> UserEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		user = self.factory.model_to_entity(model)
		return user
	
	def get_by_email(self, email: str) -> UserEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.email == email,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		user = self.factory.model_to_entity(model)
		return user
	
	def save(self, user: UserEntity) -> UserEntity:
		model = self.model()
		
		model.username = user.username or model.username
		model.full_name = user.full_name or model.full_name
		model.email = user.email or model.email
		model.passowrd = user.passowrd or model.passowrd
		model.status = user.status or model.status
		model.metadata_ = user.metadata_ or model.metadata_
		
		self.session.add(model)
		self.session.commit()

		user = self.factory.model_to_entity(model)

		return user

	def update(self, id: int, user: UserEntity) -> UserEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return user
		
		model.username = user.username or model.username
		model.full_name = user.full_name or model.full_name
		model.email = user.email or model.email
		model.passowrd = user.passowrd or model.passowrd
		model.status = user.status or model.status
		model.metadata_ = user.metadata_ or model.metadata_
		
		self.session.commit()

		user = self.factory.model_to_entity(model)

		return user

	def delete(self, id: int) -> UserEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		user = self.factory.model_to_entity(model)

		if model is None: return user

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return user