from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.partenaire_commercial import PartenaireCommercial
from .abstraction import IPartenaireCommercialFactory, IPartenaireCommercialRepository
from .entity import PartenaireCommercialEntity

class PartenaireCommercialRepository(IPartenaireCommercialRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPartenaireCommercialFactory
	):
		self.model = PartenaireCommercial
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PartenaireCommercialEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		partenaire_commercials = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(partenaire_commercials)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PartenaireCommercialEntity], dict[str, Any]]:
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
		partenaire_commercials =  partenaire_commercials = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		partenaire_commercial_list = list(partenaire_commercials)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(partenaire_commercial_list[:]),
			'total': total,
		}

		return (
			partenaire_commercial_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PartenaireCommercialEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		partenaire_commercial = self.factory.model_to_entity(model)
		return partenaire_commercial
	
	def save(self, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercialEntity:
		model = self.model()
		
		model.nom = partenaire_commercial.nom or model.nom
		model.typeActivite = partenaire_commercial.typeActivite or model.typeActivite
		model.nationalite = partenaire_commercial.nationalite or model.nationalite
		model.naturePartenariat = partenaire_commercial.naturePartenariat or model.naturePartenariat
		model.adresse = partenaire_commercial.adresse or model.adresse
		
		self.session.add(model)
		self.session.commit()

		partenaire_commercial = self.factory.model_to_entity(model)

		return partenaire_commercial

	def update(self, id: int, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercialEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return partenaire_commercial
		
		model.nom = partenaire_commercial.nom or model.nom
		model.typeActivite = partenaire_commercial.typeActivite or model.typeActivite
		model.nationalite = partenaire_commercial.nationalite or model.nationalite
		model.naturePartenariat = partenaire_commercial.naturePartenariat or model.naturePartenariat
		model.adresse = partenaire_commercial.adresse or model.adresse
		
		self.session.commit()

		partenaire_commercial = self.factory.model_to_entity(model)

		return partenaire_commercial

	def delete(self, id: int) -> PartenaireCommercialEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		partenaire_commercial = self.factory.model_to_entity(model)

		if model is None: return partenaire_commercial

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return partenaire_commercial