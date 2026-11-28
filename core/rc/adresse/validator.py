from typing import Any

from ....schemas.rc.adresse import AdresseSchema
from .abstraction import IAdresseValidator
from .entity import AdresseEntity

class AdresseValidator(IAdresseValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = AdresseSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> AdresseEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		adresse = AdresseEntity(
			id=None,
			rue=data_to_dict.get('rue', None),
			numero=data_to_dict.get('numero', None),
			immeuble=data_to_dict.get('immeuble', None),
			etage=data_to_dict.get('etage', None),
			porte=data_to_dict.get('porte', None),
			commune=data_to_dict.get('commune', None),
			quartier=data_to_dict.get('quartier', None),
			ville=data_to_dict.get('ville', None),
			codePostal=data_to_dict.get('codePostal', None),
			pays=data_to_dict.get('pays', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return adresse