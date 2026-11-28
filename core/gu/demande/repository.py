from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ...models.demande import Demande
from .abstraction import IDemandeFactory, IDemandeRepository
from .entity import DemandeEntity

class DemandeRepository(IDemandeRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IDemandeFactory
	):
		self.model = Demande
		self.session = session
		self.factory = factory

	def get_all(self) -> List[DemandeEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		demandes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demandes)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]:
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
		demandes =  demandes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demande_list = list(demandes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demande_list[:]),
			'total': total,
		}

		return (
			demande_list, 
			meta_data
		)
		
	def get_all_by_user_id(self, user_id: int) -> List[DemandeEntity]:
		models = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
			.order_by(self.model.created_at.desc())
			.all()
		)
		demandes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(demandes)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	) -> tuple[List[DemandeEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None)
			)
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		demandes =  demandes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		demande_list = list(demandes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(demande_list[:]),
			'total': total,
		}

		return (
			demande_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> DemandeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demande = self.factory.model_to_entity(model)
		return demande
	
	def get_by_user_id(
		self, id: int, user_id: int
	) -> DemandeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.user_id == user_id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		demande = self.factory.model_to_entity(model)
		return demande
	
	def save(self, demande: DemandeEntity) -> DemandeEntity:
		model = self.model()
		
		model.demarche_id = demande.demarche_id or model.demarche_id
		model.demande_id = demande.demande_id or model.demande_id
		model.step_id = demande.step_id or model.step_id
		model.user_id = demande.user_id or model.user_id
		model.code = demande.code or model.code
		model.codeDemande = demande.codeDemande or model.codeDemande
		model.title = demande.title or model.title
		model.price = demande.price or model.price
		model.status = demande.status or model.status
		model.active = demande.active or model.active
		model.position = demande.position or model.position
		model.payment_id = demande.payment_id or model.payment_id
		
		self.session.add(model)
		self.session.commit()

		demande = self.factory.model_to_entity(model)

		return demande

	def update(self, id: int, demande: DemandeEntity) -> DemandeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return demande
		
		model.demarche_id = demande.demarche_id or model.demarche_id
		model.demande_id = demande.demande_id or model.demande_id
		model.step_id = demande.step_id or model.step_id
		model.user_id = demande.user_id or model.user_id
		model.code = demande.code or model.code
		model.codeDemande = demande.codeDemande or model.codeDemande
		model.title = demande.title or model.title
		model.price = demande.price or model.price
		model.status = demande.status or model.status
		model.active = demande.active or model.active
		model.position = demande.position or model.position
		model.payment_id = demande.payment_id or model.payment_id
		
		self.session.commit()

		demande = self.factory.model_to_entity(model)

		return demande

	def delete(self, id: int) -> DemandeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		demande = self.factory.model_to_entity(model)

		if model is None: return demande

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return demande