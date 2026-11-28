from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.compte_bancaire import CompteBancaire
from .abstraction import ICompteBancaireFactory, ICompteBancaireRepository
from .entity import CompteBancaireEntity

class CompteBancaireRepository(ICompteBancaireRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICompteBancaireFactory
	):
		self.model = CompteBancaire
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CompteBancaireEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		compte_bancaires = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(compte_bancaires)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompteBancaireEntity], dict[str, Any]]:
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
		compte_bancaires =  compte_bancaires = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		compte_bancaire_list = list(compte_bancaires)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(compte_bancaire_list[:]),
			'total': total,
		}

		return (
			compte_bancaire_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CompteBancaireEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		compte_bancaire = self.factory.model_to_entity(model)
		return compte_bancaire
	
	def save(self, compte_bancaire: CompteBancaireEntity) -> CompteBancaireEntity:
		model = self.model()
		
		model.numeroCompte = compte_bancaire.numeroCompte or model.numeroCompte
		model.nomBanque = compte_bancaire.nomBanque or model.nomBanque
		model.codeBanque = compte_bancaire.codeBanque or model.codeBanque
		model.rib = compte_bancaire.rib or model.rib
		
		self.session.add(model)
		self.session.commit()

		compte_bancaire = self.factory.model_to_entity(model)

		return compte_bancaire

	def update(self, id: int, compte_bancaire: CompteBancaireEntity) -> CompteBancaireEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return compte_bancaire
		
		model.numeroCompte = compte_bancaire.numeroCompte or model.numeroCompte
		model.nomBanque = compte_bancaire.nomBanque or model.nomBanque
		model.codeBanque = compte_bancaire.codeBanque or model.codeBanque
		model.rib = compte_bancaire.rib or model.rib
		
		self.session.commit()

		compte_bancaire = self.factory.model_to_entity(model)

		return compte_bancaire

	def delete(self, id: int) -> CompteBancaireEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		compte_bancaire = self.factory.model_to_entity(model)

		if model is None: return compte_bancaire

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return compte_bancaire