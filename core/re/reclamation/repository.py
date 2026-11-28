from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.reclamation import Reclamation
from .abstraction import IReclamationFactory, IReclamationRepository
from .entity import ReclamationEntity

class ReclamationRepository(IReclamationRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IReclamationFactory
	):
		self.model = Reclamation
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ReclamationEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		reclamations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(reclamations)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ReclamationEntity], dict[str, Any]]:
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
		reclamations =  reclamations = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		reclamation_list = list(reclamations)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(reclamation_list[:]),
			'total': total,
		}

		return (
			reclamation_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ReclamationEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		reclamation = self.factory.model_to_entity(model)
		return reclamation
	
	def save(self, reclamation: ReclamationEntity) -> ReclamationEntity:
		model = self.model()
		
		model.ordre_recette_id = reclamation.ordre_recette_id or model.ordre_recette_id
		model.numeroReclamation = reclamation.numeroReclamation or model.numeroReclamation
		model.numeroOrdre = reclamation.numeroOrdre or model.numeroOrdre
		model.typeReclamation = reclamation.typeReclamation or model.typeReclamation
		model.criticite = reclamation.criticite or model.criticite
		model.objet = reclamation.objet or model.objet
		model.description = reclamation.description or model.description
		model.statut = reclamation.statut or model.statut
		model.dateCreation = reclamation.dateCreation or model.dateCreation
		
		self.session.add(model)
		self.session.commit()

		reclamation = self.factory.model_to_entity(model)

		return reclamation

	def update(self, id: int, reclamation: ReclamationEntity) -> ReclamationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return reclamation
		
		model.ordre_recette_id = reclamation.ordre_recette_id or model.ordre_recette_id
		model.numeroReclamation = reclamation.numeroReclamation or model.numeroReclamation
		model.numeroOrdre = reclamation.numeroOrdre or model.numeroOrdre
		model.typeReclamation = reclamation.typeReclamation or model.typeReclamation
		model.criticite = reclamation.criticite or model.criticite
		model.objet = reclamation.objet or model.objet
		model.description = reclamation.description or model.description
		model.statut = reclamation.statut or model.statut
		model.dateCreation = reclamation.dateCreation or model.dateCreation
		
		self.session.commit()

		reclamation = self.factory.model_to_entity(model)

		return reclamation

	def delete(self, id: int) -> ReclamationEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		reclamation = self.factory.model_to_entity(model)

		if model is None: return reclamation

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return reclamation