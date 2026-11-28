from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.ordre_recette import OrdreRecette
from .abstraction import IOrdreRecetteFactory, IOrdreRecetteRepository
from .entity import OrdreRecetteEntity

class OrdreRecetteRepository(IOrdreRecetteRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IOrdreRecetteFactory
	):
		self.model = OrdreRecette
		self.session = session
		self.factory = factory

	def get_all(self) -> List[OrdreRecetteEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		ordre_recettes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(ordre_recettes)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[OrdreRecetteEntity], dict[str, Any]]:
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
		ordre_recettes =  ordre_recettes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		ordre_recette_list = list(ordre_recettes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(ordre_recette_list[:]),
			'total': total,
		}

		return (
			ordre_recette_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> OrdreRecetteEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		ordre_recette = self.factory.model_to_entity(model)
		return ordre_recette
	
	def save(self, ordre_recette: OrdreRecetteEntity) -> OrdreRecetteEntity:
		model = self.model()
		
		model.nomContribuable = ordre_recette.nomContribuable or model.nomContribuable
		model.typeContribuable = ordre_recette.typeContribuable or model.typeContribuable
		model.emailContribuable = ordre_recette.emailContribuable or model.emailContribuable
		model.telephoneContribuable = ordre_recette.telephoneContribuable or model.telephoneContribuable
		model.natureRecette = ordre_recette.natureRecette or model.natureRecette
		model.montantTotal = ordre_recette.montantTotal or model.montantTotal
		model.montantPaye = ordre_recette.montantPaye or model.montantPaye
		model.montantRestant = ordre_recette.montantRestant or model.montantRestant
		model.devise = ordre_recette.devise or model.devise
		model.dateEcheance = ordre_recette.dateEcheance or model.dateEcheance
		model.statut = ordre_recette.statut or model.statut
		model.dateCreation = ordre_recette.dateCreation or model.dateCreation
		model.dateValidation = ordre_recette.dateValidation or model.dateValidation
		model.source = ordre_recette.source or model.source
		model.referenceDemandeSource = ordre_recette.referenceDemandeSource or model.referenceDemandeSource
		model.creeParUtilisateur = ordre_recette.creeParUtilisateur or model.creeParUtilisateur
		
		self.session.add(model)
		self.session.commit()

		ordre_recette = self.factory.model_to_entity(model)

		return ordre_recette

	def update(self, id: int, ordre_recette: OrdreRecetteEntity) -> OrdreRecetteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return ordre_recette
		
		model.nomContribuable = ordre_recette.nomContribuable or model.nomContribuable
		model.typeContribuable = ordre_recette.typeContribuable or model.typeContribuable
		model.emailContribuable = ordre_recette.emailContribuable or model.emailContribuable
		model.telephoneContribuable = ordre_recette.telephoneContribuable or model.telephoneContribuable
		model.natureRecette = ordre_recette.natureRecette or model.natureRecette
		model.montantTotal = ordre_recette.montantTotal or model.montantTotal
		model.montantPaye = ordre_recette.montantPaye or model.montantPaye
		model.montantRestant = ordre_recette.montantRestant or model.montantRestant
		model.devise = ordre_recette.devise or model.devise
		model.dateEcheance = ordre_recette.dateEcheance or model.dateEcheance
		model.statut = ordre_recette.statut or model.statut
		model.dateCreation = ordre_recette.dateCreation or model.dateCreation
		model.dateValidation = ordre_recette.dateValidation or model.dateValidation
		model.source = ordre_recette.source or model.source
		model.referenceDemandeSource = ordre_recette.referenceDemandeSource or model.referenceDemandeSource
		model.creeParUtilisateur = ordre_recette.creeParUtilisateur or model.creeParUtilisateur
		
		self.session.commit()

		ordre_recette = self.factory.model_to_entity(model)

		return ordre_recette

	def delete(self, id: int) -> OrdreRecetteEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		ordre_recette = self.factory.model_to_entity(model)

		if model is None: return ordre_recette

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return ordre_recette