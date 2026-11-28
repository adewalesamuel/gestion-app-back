from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.reglement import Reglement
from .abstraction import IReglementFactory, IReglementRepository
from .entity import ReglementEntity

class ReglementRepository(IReglementRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IReglementFactory
	):
		self.model = Reglement
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ReglementEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		reglements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(reglements)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReglementEntity], dict[str, Any]]:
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
		reglements =  reglements = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		reglement_list = list(reglements)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(reglement_list[:]),
			'total': total,
		}

		return (
			reglement_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ReglementEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		reglement = self.factory.model_to_entity(model)
		return reglement
	
	def save(self, reglement: ReglementEntity) -> ReglementEntity:
		model = self.model()
		
		model.ordre_recette_id = reglement.ordre_recette_id or model.ordre_recette_id
		model.montant = reglement.montant or model.montant
		model.devise = reglement.devise or model.devise
		model.modeReglement = reglement.modeReglement or model.modeReglement
		model.lieuPaiement = reglement.lieuPaiement or model.lieuPaiement
		model.reference = reglement.reference or model.reference
		model.datePaiement = reglement.datePaiement or model.datePaiement
		model.dateEnregistrement = reglement.dateEnregistrement or model.dateEnregistrement
		model.statut = reglement.statut or model.statut
		
		self.session.add(model)
		self.session.commit()

		reglement = self.factory.model_to_entity(model)

		return reglement

	def update(self, id: int, reglement: ReglementEntity) -> ReglementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return reglement
		
		model.ordre_recette_id = reglement.ordre_recette_id or model.ordre_recette_id
		model.montant = reglement.montant or model.montant
		model.devise = reglement.devise or model.devise
		model.modeReglement = reglement.modeReglement or model.modeReglement
		model.lieuPaiement = reglement.lieuPaiement or model.lieuPaiement
		model.reference = reglement.reference or model.reference
		model.datePaiement = reglement.datePaiement or model.datePaiement
		model.dateEnregistrement = reglement.dateEnregistrement or model.dateEnregistrement
		model.statut = reglement.statut or model.statut
		
		self.session.commit()

		reglement = self.factory.model_to_entity(model)

		return reglement

	def delete(self, id: int) -> ReglementEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		reglement = self.factory.model_to_entity(model)

		if model is None: return reglement

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return reglement