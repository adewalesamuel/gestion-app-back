from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.personne_morale import PersonneMorale
from .abstraction import IPersonneMoraleFactory, IPersonneMoraleRepository
from .entity import PersonneMoraleEntity

class PersonneMoraleRepository(IPersonneMoraleRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPersonneMoraleFactory
	):
		self.model = PersonneMorale
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PersonneMoraleEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		personne_morales = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(personne_morales)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneMoraleEntity], dict[str, Any]]:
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
		personne_morales =  personne_morales = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		personne_morale_list = list(personne_morales)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(personne_morale_list[:]),
			'total': total,
		}

		return (
			personne_morale_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PersonneMoraleEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		personne_morale = self.factory.model_to_entity(model)
		return personne_morale
	
	def save(self, personne_morale: PersonneMoraleEntity) -> PersonneMoraleEntity:
		model = self.model()
		
		model.classification_id = personne_morale.classification_id or model.classification_id
		model.type = personne_morale.type or model.type
		model.nomSociete = personne_morale.nomSociete or model.nomSociete
		model.formeJuridique = personne_morale.formeJuridique or model.formeJuridique
		model.dateCreation = personne_morale.dateCreation or model.dateCreation
		model.siegeSocial = personne_morale.siegeSocial or model.siegeSocial
		model.canalVHF = personne_morale.canalVHF or model.canalVHF
		model.portsActvites = personne_morale.portsActvites or model.portsActvites
		model.capitalSocial = personne_morale.capitalSocial or model.capitalSocial
		model.partIvoirienne = personne_morale.partIvoirienne or model.partIvoirienne
		model.compteContribuable = personne_morale.compteContribuable or model.compteContribuable
		model.actifs = personne_morale.actifs or model.actifs
		model.compteBancaires = personne_morale.compteBancaires or model.compteBancaires
		model.partenaires = personne_morale.partenaires or model.partenaires
		model.investissementPrevisionnels = personne_morale.investissementPrevisionnels or model.investissementPrevisionnels
		model.representants = personne_morale.representants or model.representants
		
		self.session.add(model)
		self.session.commit()

		personne_morale = self.factory.model_to_entity(model)

		return personne_morale

	def update(self, id: int, personne_morale: PersonneMoraleEntity) -> PersonneMoraleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return personne_morale
		
		model.classification_id = personne_morale.classification_id or model.classification_id
		model.type = personne_morale.type or model.type
		model.nomSociete = personne_morale.nomSociete or model.nomSociete
		model.formeJuridique = personne_morale.formeJuridique or model.formeJuridique
		model.dateCreation = personne_morale.dateCreation or model.dateCreation
		model.siegeSocial = personne_morale.siegeSocial or model.siegeSocial
		model.canalVHF = personne_morale.canalVHF or model.canalVHF
		model.portsActvites = personne_morale.portsActvites or model.portsActvites
		model.capitalSocial = personne_morale.capitalSocial or model.capitalSocial
		model.partIvoirienne = personne_morale.partIvoirienne or model.partIvoirienne
		model.compteContribuable = personne_morale.compteContribuable or model.compteContribuable
		model.actifs = personne_morale.actifs or model.actifs
		model.compteBancaires = personne_morale.compteBancaires or model.compteBancaires
		model.partenaires = personne_morale.partenaires or model.partenaires
		model.investissementPrevisionnels = personne_morale.investissementPrevisionnels or model.investissementPrevisionnels
		model.representants = personne_morale.representants or model.representants
		
		self.session.commit()

		personne_morale = self.factory.model_to_entity(model)

		return personne_morale

	def delete(self, id: int) -> PersonneMoraleEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		personne_morale = self.factory.model_to_entity(model)

		if model is None: return personne_morale

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return personne_morale