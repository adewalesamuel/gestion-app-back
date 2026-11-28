from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.creance import Creance
from .abstraction import ICreanceFactory, ICreanceRepository
from .entity import CreanceEntity

class CreanceRepository(ICreanceRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICreanceFactory
	):
		self.model = Creance
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CreanceEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		creances = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(creances)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CreanceEntity], dict[str, Any]]:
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
		creances =  creances = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		creance_list = list(creances)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(creance_list[:]),
			'total': total,
		}

		return (
			creance_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CreanceEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		creance = self.factory.model_to_entity(model)
		return creance
	
	def save(self, creance: CreanceEntity) -> CreanceEntity:
		model = self.model()
		
		model.ordre_recette_id = creance.ordre_recette_id or model.ordre_recette_id
		model.numeroOrdre = creance.numeroOrdre or model.numeroOrdre
		model.typeCreance = creance.typeCreance or model.typeCreance
		model.montantInitial = creance.montantInitial or model.montantInitial
		model.montantPaye = creance.montantPaye or model.montantPaye
		model.montantRestant = creance.montantRestant or model.montantRestant
		model.devise = creance.devise or model.devise
		model.dateEcheance = creance.dateEcheance or model.dateEcheance
		model.statut = creance.statut or model.statut
		model.dateCreation = creance.dateCreation or model.dateCreation
		model.joursDeRetard = creance.joursDeRetard or model.joursDeRetard
		model.tauxPaiement = creance.tauxPaiement or model.tauxPaiement
		
		self.session.add(model)
		self.session.commit()

		creance = self.factory.model_to_entity(model)

		return creance

	def update(self, id: int, creance: CreanceEntity) -> CreanceEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return creance
		
		model.ordre_recette_id = creance.ordre_recette_id or model.ordre_recette_id
		model.numeroOrdre = creance.numeroOrdre or model.numeroOrdre
		model.typeCreance = creance.typeCreance or model.typeCreance
		model.montantInitial = creance.montantInitial or model.montantInitial
		model.montantPaye = creance.montantPaye or model.montantPaye
		model.montantRestant = creance.montantRestant or model.montantRestant
		model.devise = creance.devise or model.devise
		model.dateEcheance = creance.dateEcheance or model.dateEcheance
		model.statut = creance.statut or model.statut
		model.dateCreation = creance.dateCreation or model.dateCreation
		model.joursDeRetard = creance.joursDeRetard or model.joursDeRetard
		model.tauxPaiement = creance.tauxPaiement or model.tauxPaiement
		
		self.session.commit()

		creance = self.factory.model_to_entity(model)

		return creance

	def delete(self, id: int) -> CreanceEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		creance = self.factory.model_to_entity(model)

		if model is None: return creance

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return creance