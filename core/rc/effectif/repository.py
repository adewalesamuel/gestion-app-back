from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.effectif import Effectif
from .abstraction import IEffectifFactory, IEffectifRepository
from .entity import EffectifEntity

class EffectifRepository(IEffectifRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IEffectifFactory
	):
		self.model = Effectif
		self.session = session
		self.factory = factory

	def get_all(self) -> List[EffectifEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		effectifs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(effectifs)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EffectifEntity], dict[str, Any]]:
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
		effectifs =  effectifs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		effectif_list = list(effectifs)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(effectif_list[:]),
			'total': total,
		}

		return (
			effectif_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> EffectifEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		effectif = self.factory.model_to_entity(model)
		return effectif
	
	def save(self, effectif: EffectifEntity) -> EffectifEntity:
		model = self.model()
		
		model.annee = effectif.annee or model.annee
		model.parCategorie = effectif.parCategorie or model.parCategorie
		model.total = effectif.total or model.total
		model.nationalites = effectif.nationalites or model.nationalites
		model.previsionnel = effectif.previsionnel or model.previsionnel
		
		self.session.add(model)
		self.session.commit()

		effectif = self.factory.model_to_entity(model)

		return effectif

	def update(self, id: int, effectif: EffectifEntity) -> EffectifEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return effectif
		
		model.annee = effectif.annee or model.annee
		model.parCategorie = effectif.parCategorie or model.parCategorie
		model.total = effectif.total or model.total
		model.nationalites = effectif.nationalites or model.nationalites
		model.previsionnel = effectif.previsionnel or model.previsionnel
		
		self.session.commit()

		effectif = self.factory.model_to_entity(model)

		return effectif

	def delete(self, id: int) -> EffectifEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		effectif = self.factory.model_to_entity(model)

		if model is None: return effectif

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return effectif