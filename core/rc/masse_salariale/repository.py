from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.masse_salariale import MasseSalariale
from .abstraction import IMasseSalarialeFactory, IMasseSalarialeRepository
from .entity import MasseSalarialeEntity

class MasseSalarialeRepository(IMasseSalarialeRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IMasseSalarialeFactory
	):
		self.model = MasseSalariale
		self.session = session
		self.factory = factory

	def get_all(self) -> List[MasseSalarialeEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		masse_salariales = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(masse_salariales)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[MasseSalarialeEntity], dict[str, Any]]:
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
		masse_salariales =  masse_salariales = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		masse_salariale_list = list(masse_salariales)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(masse_salariale_list[:]),
			'total': total,
		}

		return (
			masse_salariale_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> MasseSalarialeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		masse_salariale = self.factory.model_to_entity(model)
		return masse_salariale
	
	def save(self, masse_salariale: MasseSalarialeEntity) -> MasseSalarialeEntity:
		model = self.model()
		
		model.annee = masse_salariale.annee or model.annee
		model.administratif = masse_salariale.administratif or model.administratif
		model.technique = masse_salariale.technique or model.technique
		model.autres = masse_salariale.autres or model.autres
		model.total = masse_salariale.total or model.total
		
		self.session.add(model)
		self.session.commit()

		masse_salariale = self.factory.model_to_entity(model)

		return masse_salariale

	def update(self, id: int, masse_salariale: MasseSalarialeEntity) -> MasseSalarialeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return masse_salariale
		
		model.annee = masse_salariale.annee or model.annee
		model.administratif = masse_salariale.administratif or model.administratif
		model.technique = masse_salariale.technique or model.technique
		model.autres = masse_salariale.autres or model.autres
		model.total = masse_salariale.total or model.total
		
		self.session.commit()

		masse_salariale = self.factory.model_to_entity(model)

		return masse_salariale

	def delete(self, id: int) -> MasseSalarialeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		masse_salariale = self.factory.model_to_entity(model)

		if model is None: return masse_salariale

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return masse_salariale