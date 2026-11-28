from typing import Any

from ....schemas.rc.actif import ActifSchema
from .abstraction import IActifValidator
from .entity import ActifEntity

class ActifValidator(IActifValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ActifSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ActifEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		actif = ActifEntity(
			id=None,
			typeActif=data_to_dict.get('typeActif', None),
			description=data_to_dict.get('description', None),
			valeur=data_to_dict.get('valeur', None),
			dateAcquisition=data_to_dict.get('dateAcquisition', None),
			categorie=data_to_dict.get('categorie', None),
			designation=data_to_dict.get('designation', None),
			propriete=data_to_dict.get('propriete', None),
			nombre=data_to_dict.get('nombre', None),
			situationGeographique=data_to_dict.get('situationGeographique', None),
			capaciteSuperficie=data_to_dict.get('capaciteSuperficie', None),
			piecesJustificatives=data_to_dict.get('piecesJustificatives', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return actif