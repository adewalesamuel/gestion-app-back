from typing import Any

from ....schemas.rc.partenaire_commercial import PartenaireCommercialSchema
from .abstraction import IPartenaireCommercialValidator
from .entity import PartenaireCommercialEntity

class PartenaireCommercialValidator(IPartenaireCommercialValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PartenaireCommercialSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PartenaireCommercialEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		partenaire_commercial = PartenaireCommercialEntity(
			id=None,
			nom=data_to_dict.get('nom', None),
			typeActivite=data_to_dict.get('typeActivite', None),
			nationalite=data_to_dict.get('nationalite', None),
			naturePartenariat=data_to_dict.get('naturePartenariat', None),
			adresse=data_to_dict.get('adresse', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return partenaire_commercial