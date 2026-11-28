from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.profile import Profile
from .abstraction import IProfileFactory, IProfileRepository
from .entity import ProfileEntity

class ProfileRepository(IProfileRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IProfileFactory
	):
		self.model = Profile
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ProfileEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		profiles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(profiles)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ProfileEntity], dict[str, Any]]:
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
		profiles =  profiles = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		profile_list = list(profiles)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(profile_list[:]),
			'total': total,
		}

		return (
			profile_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ProfileEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		profile = self.factory.model_to_entity(model)
		return profile
	
	def save(self, profile: ProfileEntity) -> ProfileEntity:
		model = self.model()
		
		model.profile_id = profile.profile_id or model.profile_id
		model.role = profile.role or model.role
		model.description = profile.description or model.description
		
		self.session.add(model)
		self.session.commit()

		profile = self.factory.model_to_entity(model)

		return profile

	def update(self, id: int, profile: ProfileEntity) -> ProfileEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return profile
		
		model.profile_id = profile.profile_id or model.profile_id
		model.role = profile.role or model.role
		model.description = profile.description or model.description
		
		self.session.commit()

		profile = self.factory.model_to_entity(model)

		return profile

	def delete(self, id: int) -> ProfileEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		profile = self.factory.model_to_entity(model)

		if model is None: return profile

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return profile