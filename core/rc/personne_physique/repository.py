from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.personne_physique import PersonnePhysique
from .abstraction import IPersonnePhysiqueFactory, IPersonnePhysiqueRepository
from .entity import PersonnePhysiqueEntity

class PersonnePhysiqueRepository(IPersonnePhysiqueRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPersonnePhysiqueFactory
	):
		self.model = PersonnePhysique
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PersonnePhysiqueEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		personne_physiques = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(personne_physiques)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PersonnePhysiqueEntity], dict[str, Any]]:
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
		personne_physiques =  personne_physiques = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		personne_physique_list = list(personne_physiques)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(personne_physique_list[:]),
			'total': total,
		}

		return (
			personne_physique_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PersonnePhysiqueEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		personne_physique = self.factory.model_to_entity(model)
		return personne_physique
	
	def save(self, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysiqueEntity:
		model = self.model()
		
		model.classification_id = personne_physique.classification_id or model.classification_id
		model.type = personne_physique.type or model.type
		model.nom = personne_physique.nom or model.nom
		model.prenoms = personne_physique.prenoms or model.prenoms
		model.dateNaissance = personne_physique.dateNaissance or model.dateNaissance
		model.lieuNaissance = personne_physique.lieuNaissance or model.lieuNaissance
		model.nationalite = personne_physique.nationalite or model.nationalite
		model.filiation = personne_physique.filiation or model.filiation
		model.numeroDocument = personne_physique.numeroDocument or model.numeroDocument
		model.natureDocument = personne_physique.natureDocument or model.natureDocument
		model.groupeSanguin = personne_physique.groupeSanguin or model.groupeSanguin
		model.visage = personne_physique.visage or model.visage
		model.yeux = personne_physique.yeux or model.yeux
		model.taille = personne_physique.taille or model.taille
		model.poids = personne_physique.poids or model.poids
		model.signesParticuliers = personne_physique.signesParticuliers or model.signesParticuliers
		model.contacts = personne_physique.contacts or model.contacts
		model.adresse = personne_physique.adresse or model.adresse
		
		self.session.add(model)
		self.session.commit()

		personne_physique = self.factory.model_to_entity(model)

		return personne_physique

	def update(self, id: int, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysiqueEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return personne_physique
		
		model.classification_id = personne_physique.classification_id or model.classification_id
		model.type = personne_physique.type or model.type
		model.nom = personne_physique.nom or model.nom
		model.prenoms = personne_physique.prenoms or model.prenoms
		model.dateNaissance = personne_physique.dateNaissance or model.dateNaissance
		model.lieuNaissance = personne_physique.lieuNaissance or model.lieuNaissance
		model.nationalite = personne_physique.nationalite or model.nationalite
		model.filiation = personne_physique.filiation or model.filiation
		model.numeroDocument = personne_physique.numeroDocument or model.numeroDocument
		model.natureDocument = personne_physique.natureDocument or model.natureDocument
		model.groupeSanguin = personne_physique.groupeSanguin or model.groupeSanguin
		model.visage = personne_physique.visage or model.visage
		model.yeux = personne_physique.yeux or model.yeux
		model.taille = personne_physique.taille or model.taille
		model.poids = personne_physique.poids or model.poids
		model.signesParticuliers = personne_physique.signesParticuliers or model.signesParticuliers
		model.contacts = personne_physique.contacts or model.contacts
		model.adresse = personne_physique.adresse or model.adresse
		
		self.session.commit()

		personne_physique = self.factory.model_to_entity(model)

		return personne_physique

	def delete(self, id: int) -> PersonnePhysiqueEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		personne_physique = self.factory.model_to_entity(model)

		if model is None: return personne_physique

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return personne_physique