from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.coque import Coque
from .abstraction import ICoqueFactory, ICoqueRepository
from .entity import CoqueEntity

class CoqueRepository(ICoqueRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICoqueFactory
	):
		self.model = Coque
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CoqueEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		coques = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(coques)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CoqueEntity], dict[str, Any]]:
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
		coques =  coques = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		coque_list = list(coques)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(coque_list[:]),
			'total': total,
		}

		return (
			coque_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CoqueEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		coque = self.factory.model_to_entity(model)
		return coque
	
	def save(self, coque: CoqueEntity) -> CoqueEntity:
		model = self.model()
		
		model.materiau = coque.materiau or model.materiau
		model.couleur = coque.couleur or model.couleur
		model.nomnreCoques = coque.nomnreCoques or model.nomnreCoques
		model.typeCoque = coque.typeCoque or model.typeCoque
		model.dateProchaineInspection = coque.dateProchaineInspection or model.dateProchaineInspection
		model.nature = coque.nature or model.nature
		model.passageASecAnnee = coque.passageASecAnnee or model.passageASecAnnee
		model.etatGeneral = coque.etatGeneral or model.etatGeneral
		model.assechement = coque.assechement or model.assechement
		model.ouvertureEtanche = coque.ouvertureEtanche or model.ouvertureEtanche
		
		self.session.add(model)
		self.session.commit()

		coque = self.factory.model_to_entity(model)

		return coque

	def update(self, id: int, coque: CoqueEntity) -> CoqueEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return coque
		
		model.materiau = coque.materiau or model.materiau
		model.couleur = coque.couleur or model.couleur
		model.nomnreCoques = coque.nomnreCoques or model.nomnreCoques
		model.typeCoque = coque.typeCoque or model.typeCoque
		model.dateProchaineInspection = coque.dateProchaineInspection or model.dateProchaineInspection
		model.nature = coque.nature or model.nature
		model.passageASecAnnee = coque.passageASecAnnee or model.passageASecAnnee
		model.etatGeneral = coque.etatGeneral or model.etatGeneral
		model.assechement = coque.assechement or model.assechement
		model.ouvertureEtanche = coque.ouvertureEtanche or model.ouvertureEtanche
		
		self.session.commit()

		coque = self.factory.model_to_entity(model)

		return coque

	def delete(self, id: int) -> CoqueEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		coque = self.factory.model_to_entity(model)

		if model is None: return coque

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return coque