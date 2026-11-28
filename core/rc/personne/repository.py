from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.personne import Personne
from .abstraction import IPersonneFactory, IPersonneRepository
from .entity import PersonneEntity

class PersonneRepository(IPersonneRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPersonneFactory
	):
		self.model = Personne
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PersonneEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		personnes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(personnes)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonneEntity], dict[str, Any]]:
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
		personnes =  personnes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		personne_list = list(personnes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(personne_list[:]),
			'total': total,
		}

		return (
			personne_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PersonneEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		personne = self.factory.model_to_entity(model)
		return personne
	
	def save(self, personne: PersonneEntity) -> PersonneEntity:
		model = self.model()
		
		model.classification_id = personne.classification_id or model.classification_id
		model.type = personne.type or model.type
		model.nom = personne.nom or model.nom
		model.prenoms = personne.prenoms or model.prenoms
		model.dateNaissance = personne.dateNaissance or model.dateNaissance
		model.lieuNaissance = personne.lieuNaissance or model.lieuNaissance
		model.nationalite = personne.nationalite or model.nationalite
		model.filiation = personne.filiation or model.filiation
		model.contacts = personne.contacts or model.contacts
		model.adresse = personne.adresse or model.adresse
		
		self.session.add(model)
		self.session.commit()

		personne = self.factory.model_to_entity(model)

		return personne

	def update(self, id: int, personne: PersonneEntity) -> PersonneEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return personne
		
		model.classification_id = personne.classification_id or model.classification_id
		model.type = personne.type or model.type
		model.nom = personne.nom or model.nom
		model.prenoms = personne.prenoms or model.prenoms
		model.dateNaissance = personne.dateNaissance or model.dateNaissance
		model.lieuNaissance = personne.lieuNaissance or model.lieuNaissance
		model.nationalite = personne.nationalite or model.nationalite
		model.filiation = personne.filiation or model.filiation
		model.contacts = personne.contacts or model.contacts
		model.adresse = personne.adresse or model.adresse
		
		self.session.commit()

		personne = self.factory.model_to_entity(model)

		return personne

	def delete(self, id: int) -> PersonneEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		personne = self.factory.model_to_entity(model)

		if model is None: return personne

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return personne