from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.utilisateur import Utilisateur
from .abstraction import IUtilisateurFactory, IUtilisateurRepository
from .entity import UtilisateurEntity

class UtilisateurRepository(IUtilisateurRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IUtilisateurFactory
	):
		self.model = Utilisateur
		self.session = session
		self.factory = factory

	def get_all(self) -> List[UtilisateurEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		utilisateurs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(utilisateurs)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[UtilisateurEntity], dict[str, Any]]:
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
		utilisateurs =  utilisateurs = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		utilisateur_list = list(utilisateurs)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(utilisateur_list[:]),
			'total': total,
		}

		return (
			utilisateur_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> UtilisateurEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		utilisateur = self.factory.model_to_entity(model)
		return utilisateur
	
	def save(self, utilisateur: UtilisateurEntity) -> UtilisateurEntity:
		model = self.model()
		
		model.identifiant = utilisateur.identifiant or model.identifiant
		model.nom_complet = utilisateur.nom_complet or model.nom_complet
		model.role = utilisateur.role or model.role
		model.email = utilisateur.email or model.email
		model.mot_de_passe = utilisateur.mot_de_passe or model.mot_de_passe
		
		self.session.add(model)
		self.session.commit()

		utilisateur = self.factory.model_to_entity(model)

		return utilisateur

	def update(self, id: int, utilisateur: UtilisateurEntity) -> UtilisateurEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return utilisateur
		
		model.identifiant = utilisateur.identifiant or model.identifiant
		model.nom_complet = utilisateur.nom_complet or model.nom_complet
		model.role = utilisateur.role or model.role
		model.email = utilisateur.email or model.email
		model.mot_de_passe = utilisateur.mot_de_passe or model.mot_de_passe
		
		self.session.commit()

		utilisateur = self.factory.model_to_entity(model)

		return utilisateur

	def delete(self, id: int) -> UtilisateurEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		utilisateur = self.factory.model_to_entity(model)

		if model is None: return utilisateur

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return utilisateur