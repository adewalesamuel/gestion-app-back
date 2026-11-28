from typing import Any, List

from ....schemas.re.ordre_recette import OrdreRecetteSchema
from .abstraction import IOrdreRecetteFactory, IOrdreRecetteSerializer
from .entity import OrdreRecetteEntity

class OrdreRecetteSerializer(IOrdreRecetteSerializer):
	def __init__(self, factory: IOrdreRecetteFactory):
		self.schema = OrdreRecetteSchema
		self.factory = factory

	def serialize(self, ordre_recette: OrdreRecetteEntity):
		model = self.factory.entity_to_model(ordre_recette)
		return self.schema().dump(model)

	def serialize_many(
		self, ordre_recettes: List[OrdreRecetteEntity]
	) -> Any:
		model_list = map(
			lambda ordre_recette: self.factory.entity_to_model(ordre_recette),
			ordre_recettes
		)
		return self.schema(many=True).dump(list(model_list))