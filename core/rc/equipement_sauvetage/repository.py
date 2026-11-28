from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.equipement_sauvetage import EquipementSauvetage
from .abstraction import IEquipementSauvetageFactory, IEquipementSauvetageRepository
from .entity import EquipementSauvetageEntity

class EquipementSauvetageRepository(IEquipementSauvetageRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IEquipementSauvetageFactory
	):
		self.model = EquipementSauvetage
		self.session = session
		self.factory = factory

	def get_all(self) -> List[EquipementSauvetageEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		equipement_sauvetages = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(equipement_sauvetages)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[EquipementSauvetageEntity], dict[str, Any]]:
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
		equipement_sauvetages =  equipement_sauvetages = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		equipement_sauvetage_list = list(equipement_sauvetages)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(equipement_sauvetage_list[:]),
			'total': total,
		}

		return (
			equipement_sauvetage_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> EquipementSauvetageEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		equipement_sauvetage = self.factory.model_to_entity(model)
		return equipement_sauvetage
	
	def save(self, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetageEntity:
		model = self.model()
		
		model.typeEquipement = equipement_sauvetage.typeEquipement or model.typeEquipement
		model.quantite = equipement_sauvetage.quantite or model.quantite
		model.marque = equipement_sauvetage.marque or model.marque
		model.modele = equipement_sauvetage.modele or model.modele
		model.dateFabrication = equipement_sauvetage.dateFabrication or model.dateFabrication
		model.dateDerniereVerification = equipement_sauvetage.dateDerniereVerification or model.dateDerniereVerification
		
		self.session.add(model)
		self.session.commit()

		equipement_sauvetage = self.factory.model_to_entity(model)

		return equipement_sauvetage

	def update(self, id: int, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetageEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return equipement_sauvetage
		
		model.typeEquipement = equipement_sauvetage.typeEquipement or model.typeEquipement
		model.quantite = equipement_sauvetage.quantite or model.quantite
		model.marque = equipement_sauvetage.marque or model.marque
		model.modele = equipement_sauvetage.modele or model.modele
		model.dateFabrication = equipement_sauvetage.dateFabrication or model.dateFabrication
		model.dateDerniereVerification = equipement_sauvetage.dateDerniereVerification or model.dateDerniereVerification
		
		self.session.commit()

		equipement_sauvetage = self.factory.model_to_entity(model)

		return equipement_sauvetage

	def delete(self, id: int) -> EquipementSauvetageEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		equipement_sauvetage = self.factory.model_to_entity(model)

		if model is None: return equipement_sauvetage

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return equipement_sauvetage