from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.investissement import Investissement
from .abstraction import IInvestissementFactory, IInvestissementRepository
from .entity import InvestissementEntity

class InvestissementRepository(IInvestissementRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IInvestissementFactory
	):
		self.model = Investissement
		self.session = session
		self.factory = factory

	def get_all(self) -> List[InvestissementEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		investissements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(investissements)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InvestissementEntity], dict[str, Any]]:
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
		investissements =  investissements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		investissement_list = list(investissements)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(investissement_list[:]),
			'total': total,
		}

		return (
			investissement_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> InvestissementEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		investissement = self.factory.model_to_entity(model)
		return investissement
	
	def save(self, investissement: InvestissementEntity) -> InvestissementEntity:
		model = self.model()
		
		model.typeInvestissement = investissement.typeInvestissement or model.typeInvestissement
		model.montantPrevu = investissement.montantPrevu or model.montantPrevu
		model.datePrevisionnelle = investissement.datePrevisionnelle or model.datePrevisionnelle
		model.description = investissement.description or model.description
		model.annee = investissement.annee or model.annee
		model.montantPrevisionnel = investissement.montantPrevisionnel or model.montantPrevisionnel
		
		self.session.add(model)
		self.session.commit()

		investissement = self.factory.model_to_entity(model)

		return investissement

	def update(self, id: int, investissement: InvestissementEntity) -> InvestissementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return investissement
		
		model.typeInvestissement = investissement.typeInvestissement or model.typeInvestissement
		model.montantPrevu = investissement.montantPrevu or model.montantPrevu
		model.datePrevisionnelle = investissement.datePrevisionnelle or model.datePrevisionnelle
		model.description = investissement.description or model.description
		model.annee = investissement.annee or model.annee
		model.montantPrevisionnel = investissement.montantPrevisionnel or model.montantPrevisionnel
		
		self.session.commit()

		investissement = self.factory.model_to_entity(model)

		return investissement

	def delete(self, id: int) -> InvestissementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		investissement = self.factory.model_to_entity(model)

		if model is None: return investissement

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return investissement