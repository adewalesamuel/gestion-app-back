from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.in_.client import Client
from .abstraction import IClientFactory, IClientRepository
from .entity import ClientEntity

class ClientRepository(IClientRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: IClientFactory
	):
		self.model = Client
		self.session = session
		self.factory = factory

	def get_all(self) -> List[ClientEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		clients = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(clients)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[ClientEntity], dict[str, Any]]:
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
		clients =  clients = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		client_list = list(clients)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(client_list[:]),
			'total': total,
		}

		return (
			client_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> ClientEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		client = self.factory.model_to_entity(model)
		return client
	
	def save(self, client: ClientEntity) -> ClientEntity:
		model = self.model()
		
		model.nom = client.nom or model.nom
		model.type = client.type or model.type
		model.email = client.email or model.email
		model.telephone = client.telephone or model.telephone
		model.numero_agrement = client.numero_agrement or model.numero_agrement
		model.adresse = client.adresse or model.adresse
		
		self.session.add(model)
		self.session.commit()

		client = self.factory.model_to_entity(model)

		return client

	def update(self, id: int, client: ClientEntity) -> ClientEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return client
		
		model.nom = client.nom or model.nom
		model.type = client.type or model.type
		model.email = client.email or model.email
		model.telephone = client.telephone or model.telephone
		model.numero_agrement = client.numero_agrement or model.numero_agrement
		model.adresse = client.adresse or model.adresse
		
		self.session.commit()

		client = self.factory.model_to_entity(model)

		return client

	def delete(self, id: int) -> ClientEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		client = self.factory.model_to_entity(model)

		if model is None: return client

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return client