import dateutil
from datetime import datetime

from ....models.in_.client import Client
from .abstraction import IClientFactory
from .entity import ClientEntity

class ClientFactory(IClientFactory):
	def __int__(self):
		pass

	def entity_to_model(self, client: ClientEntity) -> Client:
		return Client(
			id=client.id,
			nom=client.nom,
			type=client.type,
			email=client.email,
			telephone=client.telephone,
			numero_agrement=client.numero_agrement,
			adresse=client.adresse,
			created_at=self.parse_str_to_date(client.created_at),
			updated_at=self.parse_str_to_date(client.updated_at),
			deleted_at=self.parse_str_to_date(client.deleted_at),
		)

	def model_to_entity(self, model: Client) -> ClientEntity:
		return ClientEntity(
			id=model.id,
			nom=model.nom,
			type=model.type,
			email=model.email,
			telephone=model.telephone,
			numero_agrement=model.numero_agrement,
			adresse=model.adresse,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None