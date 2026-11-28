from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.engin import Engin
from .abstraction import IEnginFactory, IEnginRepository
from .entity import EnginEntity

class EnginRepository(IEnginRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IEnginFactory
	):
		self.model = Engin
		self.session = session
		self.factory = factory

	def get_all(self) -> List[EnginEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		engins = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(engins)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EnginEntity], dict[str, Any]]:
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
		engins =  engins = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		engin_list = list(engins)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(engin_list[:]),
			'total': total,
		}

		return (
			engin_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> EnginEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		engin = self.factory.model_to_entity(model)
		return engin
	
	def save(self, engin: EnginEntity) -> EnginEntity:
		model = self.model()
		
		model.classification_id = engin.classification_id or model.classification_id
		model.proprietaire_id = engin.proprietaire_id or model.proprietaire_id
		model.operateur_id = engin.operateur_id or model.operateur_id
		model.nom = engin.nom or model.nom
		model.type = engin.type or model.type
		model.immatriculation = engin.immatriculation or model.immatriculation
		model.dateImmatriculation = engin.dateImmatriculation or model.dateImmatriculation
		model.pavillon = engin.pavillon or model.pavillon
		model.portEnregistrement = engin.portEnregistrement or model.portEnregistrement
		model.anneeConstruction = engin.anneeConstruction or model.anneeConstruction
		model.lieuConstruction = engin.lieuConstruction or model.lieuConstruction
		model.materiauxConstruction = engin.materiauxConstruction or model.materiauxConstruction
		model.membreEquipage = engin.membreEquipage or model.membreEquipage
		model.caracteristiques = engin.caracteristiques or model.caracteristiques
		model.coque = engin.coque or model.coque
		model.propulsion = engin.propulsion or model.propulsion
		model.documentsBord = engin.documentsBord or model.documentsBord
		model.equipementsProtectionIncendie = engin.equipementsProtectionIncendie or model.equipementsProtectionIncendie
		model.navigation = engin.navigation or model.navigation
		model.hygiene = engin.hygiene or model.hygiene
		
		self.session.add(model)
		self.session.commit()

		engin = self.factory.model_to_entity(model)

		return engin

	def update(self, id: int, engin: EnginEntity) -> EnginEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return engin
		
		model.classification_id = engin.classification_id or model.classification_id
		model.proprietaire_id = engin.proprietaire_id or model.proprietaire_id
		model.operateur_id = engin.operateur_id or model.operateur_id
		model.nom = engin.nom or model.nom
		model.type = engin.type or model.type
		model.immatriculation = engin.immatriculation or model.immatriculation
		model.dateImmatriculation = engin.dateImmatriculation or model.dateImmatriculation
		model.pavillon = engin.pavillon or model.pavillon
		model.portEnregistrement = engin.portEnregistrement or model.portEnregistrement
		model.anneeConstruction = engin.anneeConstruction or model.anneeConstruction
		model.lieuConstruction = engin.lieuConstruction or model.lieuConstruction
		model.materiauxConstruction = engin.materiauxConstruction or model.materiauxConstruction
		model.membreEquipage = engin.membreEquipage or model.membreEquipage
		model.caracteristiques = engin.caracteristiques or model.caracteristiques
		model.coque = engin.coque or model.coque
		model.propulsion = engin.propulsion or model.propulsion
		model.documentsBord = engin.documentsBord or model.documentsBord
		model.equipementsProtectionIncendie = engin.equipementsProtectionIncendie or model.equipementsProtectionIncendie
		model.navigation = engin.navigation or model.navigation
		model.hygiene = engin.hygiene or model.hygiene
		
		self.session.commit()

		engin = self.factory.model_to_entity(model)

		return engin

	def delete(self, id: int) -> EnginEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		engin = self.factory.model_to_entity(model)

		if model is None: return engin

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return engin