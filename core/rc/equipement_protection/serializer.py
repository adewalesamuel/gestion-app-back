from typing import Any, List

from ....schemas.rc.equipement_protection import EquipementProtectionSchema
from .abstraction import IEquipementProtectionFactory, IEquipementProtectionSerializer
from .entity import EquipementProtectionEntity

class EquipementProtectionSerializer(IEquipementProtectionSerializer):
	def __init__(self, factory: IEquipementProtectionFactory):
		self.schema = EquipementProtectionSchema
		self.factory = factory

	def serialize(self, equipement_protection: EquipementProtectionEntity):
		model = self.factory.entity_to_model(equipement_protection)
		return self.schema().dump(model)

	def serialize_many(
		self, equipement_protections: List[EquipementProtectionEntity]
	) -> Any:
		model_list = map(
			lambda equipement_protection: self.factory.entity_to_model(equipement_protection),
			equipement_protections
		)
		return self.schema(many=True).dump(list(model_list))