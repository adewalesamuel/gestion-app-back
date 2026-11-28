from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.adresse import Adresse
from .abstraction import IAdresseFactory, IAdresseRepository
from .entity import AdresseEntity

class AdresseRepository(IAdresseRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IAdresseFactory
	):
		self.model = Adresse
		self.session = session
		self.factory = factory

	def get_all(self) -> List[AdresseEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		adresses = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(adresses)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[AdresseEntity], dict[str, Any]]:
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
		adresses =  adresses = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		adresse_list = list(adresses)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(adresse_list[:]),
			'total': total,
		}

		return (
			adresse_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> AdresseEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		adresse = self.factory.model_to_entity(model)
		return adresse
	
	def save(self, adresse: AdresseEntity) -> AdresseEntity:
		model = self.model()
		
		model.rue = adresse.rue or model.rue
		model.numero = adresse.numero or model.numero
		model.immeuble = adresse.immeuble or model.immeuble
		model.etage = adresse.etage or model.etage
		model.porte = adresse.porte or model.porte
		model.commune = adresse.commune or model.commune
		model.quartier = adresse.quartier or model.quartier
		model.ville = adresse.ville or model.ville
		model.codePostal = adresse.codePostal or model.codePostal
		model.pays = adresse.pays or model.pays
		
		self.session.add(model)
		self.session.commit()

		adresse = self.factory.model_to_entity(model)

		return adresse

	def update(self, id: int, adresse: AdresseEntity) -> AdresseEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return adresse
		
		model.rue = adresse.rue or model.rue
		model.numero = adresse.numero or model.numero
		model.immeuble = adresse.immeuble or model.immeuble
		model.etage = adresse.etage or model.etage
		model.porte = adresse.porte or model.porte
		model.commune = adresse.commune or model.commune
		model.quartier = adresse.quartier or model.quartier
		model.ville = adresse.ville or model.ville
		model.codePostal = adresse.codePostal or model.codePostal
		model.pays = adresse.pays or model.pays
		
		self.session.commit()

		adresse = self.factory.model_to_entity(model)

		return adresse

	def delete(self, id: int) -> AdresseEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		adresse = self.factory.model_to_entity(model)

		if model is None: return adresse

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return adresse