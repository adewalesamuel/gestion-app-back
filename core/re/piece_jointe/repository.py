from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.re.piece_jointe import PieceJointe
from .abstraction import IPieceJointeFactory, IPieceJointeRepository
from .entity import PieceJointeEntity

class PieceJointeRepository(IPieceJointeRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IPieceJointeFactory
	):
		self.model = PieceJointe
		self.session = session
		self.factory = factory

	def get_all(self) -> List[PieceJointeEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		piece_jointes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(piece_jointes)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PieceJointeEntity], dict[str, Any]]:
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
		piece_jointes =  piece_jointes = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		piece_jointe_list = list(piece_jointes)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(piece_jointe_list[:]),
			'total': total,
		}

		return (
			piece_jointe_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> PieceJointeEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		piece_jointe = self.factory.model_to_entity(model)
		return piece_jointe
	
	def save(self, piece_jointe: PieceJointeEntity) -> PieceJointeEntity:
		model = self.model()
		
		model.ordre_recette_id = piece_jointe.ordre_recette_id or model.ordre_recette_id
		model.url = piece_jointe.url or model.url
		model.nom_fichier = piece_jointe.nom_fichier or model.nom_fichier
		
		self.session.add(model)
		self.session.commit()

		piece_jointe = self.factory.model_to_entity(model)

		return piece_jointe

	def update(self, id: int, piece_jointe: PieceJointeEntity) -> PieceJointeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return piece_jointe
		
		model.ordre_recette_id = piece_jointe.ordre_recette_id or model.ordre_recette_id
		model.url = piece_jointe.url or model.url
		model.nom_fichier = piece_jointe.nom_fichier or model.nom_fichier
		
		self.session.commit()

		piece_jointe = self.factory.model_to_entity(model)

		return piece_jointe

	def delete(self, id: int) -> PieceJointeEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		piece_jointe = self.factory.model_to_entity(model)

		if model is None: return piece_jointe

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return piece_jointe