from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.propulsion import Propulsion
from .abstraction import IPropulsionFactory, IPropulsionRepository
from .entity import PropulsionEntity

class PropulsionRepository(IPropulsionRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPropulsionFactory
	):
		self.model = Propulsion
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PropulsionEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		propulsions = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(propulsions)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PropulsionEntity], dict[str, Any]]:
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
		propulsions =  propulsions = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		propulsion_list = list(propulsions)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(propulsion_list[:]),
			'total': total,
		}

		return (
			propulsion_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PropulsionEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		propulsion = self.factory.model_to_entity(model)
		return propulsion
	
	def save(self, propulsion: PropulsionEntity) -> PropulsionEntity:
		model = self.model()
		
		model.typePropulsion = propulsion.typePropulsion or model.typePropulsion
		model.nombreMoteurs = propulsion.nombreMoteurs or model.nombreMoteurs
		model.puissanceTotale = propulsion.puissanceTotale or model.puissanceTotale
		model.carburant = propulsion.carburant or model.carburant
		
		self.session.add(model)
		self.session.commit()

		propulsion = self.factory.model_to_entity(model)

		return propulsion

	def update(self, id: int, propulsion: PropulsionEntity) -> PropulsionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return propulsion
		
		model.typePropulsion = propulsion.typePropulsion or model.typePropulsion
		model.nombreMoteurs = propulsion.nombreMoteurs or model.nombreMoteurs
		model.puissanceTotale = propulsion.puissanceTotale or model.puissanceTotale
		model.carburant = propulsion.carburant or model.carburant
		
		self.session.commit()

		propulsion = self.factory.model_to_entity(model)

		return propulsion

	def delete(self, id: int) -> PropulsionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		propulsion = self.factory.model_to_entity(model)

		if model is None: return propulsion

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return propulsion