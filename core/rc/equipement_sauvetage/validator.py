from typing import Any

from ....schemas.rc.equipement_sauvetage import EquipementSauvetageSchema
from .abstraction import IEquipementSauvetageValidator
from .entity import EquipementSauvetageEntity

class EquipementSauvetageValidator(IEquipementSauvetageValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = EquipementSauvetageSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> EquipementSauvetageEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		equipement_sauvetage = EquipementSauvetageEntity(
			id=None,
			typeEquipement=data_to_dict.get('typeEquipement', None),
			quantite=data_to_dict.get('quantite', None),
			marque=data_to_dict.get('marque', None),
			modele=data_to_dict.get('modele', None),
			dateFabrication=data_to_dict.get('dateFabrication', None),
			dateDerniereVerification=data_to_dict.get('dateDerniereVerification', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return equipement_sauvetage