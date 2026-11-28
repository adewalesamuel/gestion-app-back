from typing import Any

from ....schemas.rc.engin import EnginSchema
from .abstraction import IEnginValidator
from .entity import EnginEntity

class EnginValidator(IEnginValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = EnginSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> EnginEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		engin = EnginEntity(
			id=None,
			classification_id=data_to_dict.get('classification_id', None),
			proprietaire_id=data_to_dict.get('proprietaire_id', None),
			operateur_id=data_to_dict.get('operateur_id', None),
			nom=data_to_dict.get('nom', None),
			type=data_to_dict.get('type', None),
			immatriculation=data_to_dict.get('immatriculation', None),
			dateImmatriculation=data_to_dict.get('dateImmatriculation', None),
			pavillon=data_to_dict.get('pavillon', None),
			portEnregistrement=data_to_dict.get('portEnregistrement', None),
			anneeConstruction=data_to_dict.get('anneeConstruction', None),
			lieuConstruction=data_to_dict.get('lieuConstruction', None),
			materiauxConstruction=data_to_dict.get('materiauxConstruction', None),
			membreEquipage=data_to_dict.get('membreEquipage', None),
			caracteristiques=data_to_dict.get('caracteristiques', None),
			coque=data_to_dict.get('coque', None),
			propulsion=data_to_dict.get('propulsion', None),
			documentsBord=data_to_dict.get('documentsBord', None),
			equipementsProtectionIncendie=data_to_dict.get('equipementsProtectionIncendie', None),
			navigation=data_to_dict.get('navigation', None),
			hygiene=data_to_dict.get('hygiene', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return engin