from typing import Any

from ....schemas.in_.rapport_visite import RapportVisiteSchema
from .abstraction import IRapportVisiteValidator
from .entity import RapportVisiteEntity

class RapportVisiteValidator(IRapportVisiteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = RapportVisiteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> RapportVisiteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		rapport_visite = RapportVisiteEntity(
			id=None,
			visite_id=data_to_dict.get('visite_id', None),
			utilisateur_id=data_to_dict.get('utilisateur_id', None),
			date_rapport=data_to_dict.get('date_rapport', None),
			observations=data_to_dict.get('observations', None),
			url_document=data_to_dict.get('url_document', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return rapport_visite