from typing import Any, List

from ....schemas.rc.equipement_sauvetage import EquipementSauvetageSchema
from .abstraction import IEquipementSauvetageFactory, IEquipementSauvetageSerializer
from .entity import EquipementSauvetageEntity

class EquipementSauvetageSerializer(IEquipementSauvetageSerializer):
	def __init__(self, factory: IEquipementSauvetageFactory):
		self.schema = EquipementSauvetageSchema
		self.factory = factory

	def serialize(self, equipement_sauvetage: EquipementSauvetageEntity):
		model = self.factory.entity_to_model(equipement_sauvetage)
		return self.schema().dump(model)

	def serialize_many(
		self, equipement_sauvetages: List[EquipementSauvetageEntity]
	) -> Any:
		model_list = map(
			lambda equipement_sauvetage: self.factory.entity_to_model(equipement_sauvetage),
			equipement_sauvetages
		)
		return self.schema(many=True).dump(list(model_list))