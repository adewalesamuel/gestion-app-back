from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.equipement_protection import EquipementProtection
from .abstraction import IEquipementProtectionFactory, IEquipementProtectionRepository
from .entity import EquipementProtectionEntity

class EquipementProtectionRepository(IEquipementProtectionRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IEquipementProtectionFactory
	):
		self.model = EquipementProtection
		self.session = session
		self.factory = factory

	def get_all(self) -> List[EquipementProtectionEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		equipement_protections = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(equipement_protections)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementProtectionEntity], dict[str, Any]]:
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
		equipement_protections =  equipement_protections = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		equipement_protection_list = list(equipement_protections)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(equipement_protection_list[:]),
			'total': total,
		}

		return (
			equipement_protection_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> EquipementProtectionEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		equipement_protection = self.factory.model_to_entity(model)
		return equipement_protection
	
	def save(self, equipement_protection: EquipementProtectionEntity) -> EquipementProtectionEntity:
		model = self.model()
		
		model.typeEquipement = equipement_protection.typeEquipement or model.typeEquipement
		model.marque = equipement_protection.marque or model.marque
		model.modele = equipement_protection.modele or model.modele
		model.dateFabrication = equipement_protection.dateFabrication or model.dateFabrication
		model.dateDerniereVerification = equipement_protection.dateDerniereVerification or model.dateDerniereVerification
		model.dateProchaineVerification = equipement_protection.dateProchaineVerification or model.dateProchaineVerification
		
		self.session.add(model)
		self.session.commit()

		equipement_protection = self.factory.model_to_entity(model)

		return equipement_protection

	def update(self, id: int, equipement_protection: EquipementProtectionEntity) -> EquipementProtectionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return equipement_protection
		
		model.typeEquipement = equipement_protection.typeEquipement or model.typeEquipement
		model.marque = equipement_protection.marque or model.marque
		model.modele = equipement_protection.modele or model.modele
		model.dateFabrication = equipement_protection.dateFabrication or model.dateFabrication
		model.dateDerniereVerification = equipement_protection.dateDerniereVerification or model.dateDerniereVerification
		model.dateProchaineVerification = equipement_protection.dateProchaineVerification or model.dateProchaineVerification
		
		self.session.commit()

		equipement_protection = self.factory.model_to_entity(model)

		return equipement_protection

	def delete(self, id: int) -> EquipementProtectionEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		equipement_protection = self.factory.model_to_entity(model)

		if model is None: return equipement_protection

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return equipement_protection