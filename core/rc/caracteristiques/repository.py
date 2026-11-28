from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.caracteristiques import Caracteristiques
from .abstraction import ICaracteristiquesFactory, ICaracteristiquesRepository
from .entity import CaracteristiquesEntity

class CaracteristiquesRepository(ICaracteristiquesRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICaracteristiquesFactory
	):
		self.model = Caracteristiques
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CaracteristiquesEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		caracteristiquess = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(caracteristiquess)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CaracteristiquesEntity], dict[str, Any]]:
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
		caracteristiquess =  caracteristiquess = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		caracteristiques_list = list(caracteristiquess)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(caracteristiques_list[:]),
			'total': total,
		}

		return (
			caracteristiques_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CaracteristiquesEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		caracteristiques = self.factory.model_to_entity(model)
		return caracteristiques
	
	def save(self, caracteristiques: CaracteristiquesEntity) -> CaracteristiquesEntity:
		model = self.model()
		
		model.longueurHorstTout = caracteristiques.longueurHorstTout or model.longueurHorstTout
		model.largeurHorsTout = caracteristiques.largeurHorsTout or model.largeurHorsTout
		model.tirantEau = caracteristiques.tirantEau or model.tirantEau
		model.tonnageBrut = caracteristiques.tonnageBrut or model.tonnageBrut
		model.tonnageNet = caracteristiques.tonnageNet or model.tonnageNet
		model.puissanceMoteur = caracteristiques.puissanceMoteur or model.puissanceMoteur
		
		self.session.add(model)
		self.session.commit()

		caracteristiques = self.factory.model_to_entity(model)

		return caracteristiques

	def update(self, id: int, caracteristiques: CaracteristiquesEntity) -> CaracteristiquesEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return caracteristiques
		
		model.longueurHorstTout = caracteristiques.longueurHorstTout or model.longueurHorstTout
		model.largeurHorsTout = caracteristiques.largeurHorsTout or model.largeurHorsTout
		model.tirantEau = caracteristiques.tirantEau or model.tirantEau
		model.tonnageBrut = caracteristiques.tonnageBrut or model.tonnageBrut
		model.tonnageNet = caracteristiques.tonnageNet or model.tonnageNet
		model.puissanceMoteur = caracteristiques.puissanceMoteur or model.puissanceMoteur
		
		self.session.commit()

		caracteristiques = self.factory.model_to_entity(model)

		return caracteristiques

	def delete(self, id: int) -> CaracteristiquesEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		caracteristiques = self.factory.model_to_entity(model)

		if model is None: return caracteristiques

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return caracteristiques