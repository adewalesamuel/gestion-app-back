from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.authority import Authority
from .abstraction import IAuthorityFactory, IAuthorityRepository
from .entity import AuthorityEntity

class AuthorityRepository(IAuthorityRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAuthorityFactory
	):
		self.model = Authority
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AuthorityEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		authoritys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(authoritys)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]:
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
		authoritys =  authoritys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		authority_list = list(authoritys)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(authority_list[:]),
			'total': total,
		}

		return (
			authority_list, 
			meta_data
		)
		
	def get_all_by_user_id(self, user_id: int) -> List[AuthorityEntity]:
		models = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
			.order_by(self.model.created_at.desc())
			.all()
		)
		authoritys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(authoritys)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[AuthorityEntity], dict[str, Any]]:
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
		authoritys =  authoritys = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		authority_list = list(authoritys)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(authority_list[:]),
			'total': total,
		}

		return (
			authority_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AuthorityEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		authority = self.factory.model_to_entity(model)
		return authority
	
	def get_by_user_id(
		self, id: int, user_id: int
	) -> AuthorityEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		authority = self.factory.model_to_entity(model)
		return authority
	
	def save(self, authority: AuthorityEntity) -> AuthorityEntity:
		model = self.model()
		
		model.user_id = authority.user_id or model.user_id
		model.name = authority.name or model.name
		model.description = authority.description or model.description
		model.permissions = authority.permissions or model.permissions
		
		self.session.add(model)
		self.session.commit()

		authority = self.factory.model_to_entity(model)

		return authority

	def update(self, id: int, authority: AuthorityEntity) -> AuthorityEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return authority
		
		model.user_id = authority.user_id or model.user_id
		model.name = authority.name or model.name
		model.description = authority.description or model.description
		model.permissions = authority.permissions or model.permissions
		
		self.session.commit()

		authority = self.factory.model_to_entity(model)

		return authority

	def delete(self, id: int) -> AuthorityEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		authority = self.factory.model_to_entity(model)

		if model is None: return authority

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return authority