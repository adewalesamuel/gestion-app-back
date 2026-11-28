from typing import Any

from ....schemas.rc.equipement_protection import EquipementProtectionSchema
from .abstraction import IEquipementProtectionValidator
from .entity import EquipementProtectionEntity

class EquipementProtectionValidator(IEquipementProtectionValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = EquipementProtectionSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> EquipementProtectionEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		equipement_protection = EquipementProtectionEntity(
			id=None,
			typeEquipement=data_to_dict.get('typeEquipement', None),
			marque=data_to_dict.get('marque', None),
			modele=data_to_dict.get('modele', None),
			dateFabrication=data_to_dict.get('dateFabrication', None),
			dateDerniereVerification=data_to_dict.get('dateDerniereVerification', None),
			dateProchaineVerification=data_to_dict.get('dateProchaineVerification', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return equipement_protection