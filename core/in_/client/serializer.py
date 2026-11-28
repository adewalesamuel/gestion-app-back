from typing import Any, List

from ....schemas.in_.client import ClientSchema
from .abstraction import IClientFactory, IClientSerializer
from .entity import ClientEntity

class ClientSerializer(IClientSerializer):
	def __init__(self, factory: IClientFactory):
		self.schema = ClientSchema
		self.factory = factory

	def serialize(self, client: ClientEntity):
		model = self.factory.entity_to_model(client)
		return self.schema().dump(model)

	def serialize_many(
		self, clients: List[ClientEntity]
	) -> Any:
		model_list = map(
			lambda client: self.factory.entity_to_model(client),
			clients
		)
		return self.schema(many=True).dump(list(model_list))