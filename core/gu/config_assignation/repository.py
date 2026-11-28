from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.gu.config_assignation import ConfigAssignation
from .abstraction import IConfigAssignationFactory, IConfigAssignationRepository
from .entity import ConfigAssignationEntity

class ConfigAssignationRepository(IConfigAssignationRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IConfigAssignationFactory
	):
		self.model = ConfigAssignation
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ConfigAssignationEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		config_assignations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(config_assignations)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ConfigAssignationEntity], dict[str, Any]]:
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
		config_assignations =  config_assignations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		config_assignation_list = list(config_assignations)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(config_assignation_list[:]),
			'total': total,
		}

		return (
			config_assignation_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ConfigAssignationEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		config_assignation = self.factory.model_to_entity(model)
		return config_assignation
	
	def save(self, config_assignation: ConfigAssignationEntity) -> ConfigAssignationEntity:
		model = self.model()
		
		model.step_id = config_assignation.step_id or model.step_id
		model.profile_id = config_assignation.profile_id or model.profile_id
		model.required = config_assignation.required or model.required
		
		self.session.add(model)
		self.session.commit()

		config_assignation = self.factory.model_to_entity(model)

		return config_assignation

	def update(self, id: int, config_assignation: ConfigAssignationEntity) -> ConfigAssignationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return config_assignation
		
		model.step_id = config_assignation.step_id or model.step_id
		model.profile_id = config_assignation.profile_id or model.profile_id
		model.required = config_assignation.required or model.required
		
		self.session.commit()

		config_assignation = self.factory.model_to_entity(model)

		return config_assignation

	def delete(self, id: int) -> ConfigAssignationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		config_assignation = self.factory.model_to_entity(model)

		if model is None: return config_assignation

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return config_assignation