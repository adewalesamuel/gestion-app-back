from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.rendement import Rendement
from .abstraction import IRendementFactory, IRendementRepository
from .entity import RendementEntity

class RendementRepository(IRendementRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IRendementFactory
	):
		self.model = Rendement
		self.session = session
		self.factory = factory

	def get_all(self) -> List[RendementEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		rendements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(rendements)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[RendementEntity], dict[str, Any]]:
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
		rendements =  rendements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		rendement_list = list(rendements)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(rendement_list[:]),
			'total': total,
		}

		return (
			rendement_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> RendementEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		rendement = self.factory.model_to_entity(model)
		return rendement
	
	def save(self, rendement: RendementEntity) -> RendementEntity:
		model = self.model()
		
		model.annee = rendement.annee or model.annee
		model.tonnageManutentionne = rendement.tonnageManutentionne or model.tonnageManutentionne
		model.nombreNaviresConsignes = rendement.nombreNaviresConsignes or model.nombreNaviresConsignes
		
		self.session.add(model)
		self.session.commit()

		rendement = self.factory.model_to_entity(model)

		return rendement

	def update(self, id: int, rendement: RendementEntity) -> RendementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return rendement
		
		model.annee = rendement.annee or model.annee
		model.tonnageManutentionne = rendement.tonnageManutentionne or model.tonnageManutentionne
		model.nombreNaviresConsignes = rendement.nombreNaviresConsignes or model.nombreNaviresConsignes
		
		self.session.commit()

		rendement = self.factory.model_to_entity(model)

		return rendement

	def delete(self, id: int) -> RendementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		rendement = self.factory.model_to_entity(model)

		if model is None: return rendement

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return rendement