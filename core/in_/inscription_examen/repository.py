from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.inscription_examen import InscriptionExamen
from .abstraction import IInscriptionExamenFactory, IInscriptionExamenRepository
from .entity import InscriptionExamenEntity

class InscriptionExamenRepository(IInscriptionExamenRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IInscriptionExamenFactory
	):
		self.model = InscriptionExamen
		self.session = session
		self.factory = factory

	def get_all(self) -> List[InscriptionExamenEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		inscription_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(inscription_examens)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[InscriptionExamenEntity], dict[str, Any]]:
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
		inscription_examens =  inscription_examens = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		inscription_examen_list = list(inscription_examens)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(inscription_examen_list[:]),
			'total': total,
		}

		return (
			inscription_examen_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> InscriptionExamenEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		inscription_examen = self.factory.model_to_entity(model)
		return inscription_examen
	
	def save(self, inscription_examen: InscriptionExamenEntity) -> InscriptionExamenEntity:
		model = self.model()
		
		model.examen_id = inscription_examen.examen_id or model.examen_id
		model.dossier_permis_id = inscription_examen.dossier_permis_id or model.dossier_permis_id
		model.resultat = inscription_examen.resultat or model.resultat
		
		self.session.add(model)
		self.session.commit()

		inscription_examen = self.factory.model_to_entity(model)

		return inscription_examen

	def update(self, id: int, inscription_examen: InscriptionExamenEntity) -> InscriptionExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return inscription_examen
		
		model.examen_id = inscription_examen.examen_id or model.examen_id
		model.dossier_permis_id = inscription_examen.dossier_permis_id or model.dossier_permis_id
		model.resultat = inscription_examen.resultat or model.resultat
		
		self.session.commit()

		inscription_examen = self.factory.model_to_entity(model)

		return inscription_examen

	def delete(self, id: int) -> InscriptionExamenEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		inscription_examen = self.factory.model_to_entity(model)

		if model is None: return inscription_examen

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return inscription_examen