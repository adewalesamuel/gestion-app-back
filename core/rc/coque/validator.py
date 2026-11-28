from typing import Any

from ....schemas.rc.coque import CoqueSchema
from .abstraction import ICoqueValidator
from .entity import CoqueEntity

class CoqueValidator(ICoqueValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CoqueSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CoqueEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		coque = CoqueEntity(
			id=None,
			materiau=data_to_dict.get('materiau', None),
			couleur=data_to_dict.get('couleur', None),
			nomnreCoques=data_to_dict.get('nomnreCoques', None),
			typeCoque=data_to_dict.get('typeCoque', None),
			dateProchaineInspection=data_to_dict.get('dateProchaineInspection', None),
			nature=data_to_dict.get('nature', None),
			passageASecAnnee=data_to_dict.get('passageASecAnnee', None),
			etatGeneral=data_to_dict.get('etatGeneral', None),
			assechement=data_to_dict.get('assechement', None),
			ouvertureEtanche=data_to_dict.get('ouvertureEtanche', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return coque