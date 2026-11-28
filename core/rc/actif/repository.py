from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.actif import Actif
from .abstraction import IActifFactory, IActifRepository
from .entity import ActifEntity

class ActifRepository(IActifRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IActifFactory
	):
		self.model = Actif
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ActifEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		actifs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(actifs)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ActifEntity], dict[str, Any]]:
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
		actifs =  actifs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		actif_list = list(actifs)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(actif_list[:]),
			'total': total,
		}

		return (
			actif_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ActifEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		actif = self.factory.model_to_entity(model)
		return actif
	
	def save(self, actif: ActifEntity) -> ActifEntity:
		model = self.model()
		
		model.typeActif = actif.typeActif or model.typeActif
		model.description = actif.description or model.description
		model.valeur = actif.valeur or model.valeur
		model.dateAcquisition = actif.dateAcquisition or model.dateAcquisition
		model.categorie = actif.categorie or model.categorie
		model.designation = actif.designation or model.designation
		model.propriete = actif.propriete or model.propriete
		model.nombre = actif.nombre or model.nombre
		model.situationGeographique = actif.situationGeographique or model.situationGeographique
		model.capaciteSuperficie = actif.capaciteSuperficie or model.capaciteSuperficie
		model.piecesJustificatives = actif.piecesJustificatives or model.piecesJustificatives
		
		self.session.add(model)
		self.session.commit()

		actif = self.factory.model_to_entity(model)

		return actif

	def update(self, id: int, actif: ActifEntity) -> ActifEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return actif
		
		model.typeActif = actif.typeActif or model.typeActif
		model.description = actif.description or model.description
		model.valeur = actif.valeur or model.valeur
		model.dateAcquisition = actif.dateAcquisition or model.dateAcquisition
		model.categorie = actif.categorie or model.categorie
		model.designation = actif.designation or model.designation
		model.propriete = actif.propriete or model.propriete
		model.nombre = actif.nombre or model.nombre
		model.situationGeographique = actif.situationGeographique or model.situationGeographique
		model.capaciteSuperficie = actif.capaciteSuperficie or model.capaciteSuperficie
		model.piecesJustificatives = actif.piecesJustificatives or model.piecesJustificatives
		
		self.session.commit()

		actif = self.factory.model_to_entity(model)

		return actif

	def delete(self, id: int) -> ActifEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		actif = self.factory.model_to_entity(model)

		if model is None: return actif

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return actif