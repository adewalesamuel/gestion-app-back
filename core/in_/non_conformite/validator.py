from typing import Any

from ....schemas.in_.non_conformite import NonConformiteSchema
from .abstraction import INonConformiteValidator
from .entity import NonConformiteEntity

class NonConformiteValidator(INonConformiteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = NonConformiteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> NonConformiteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		non_conformite = NonConformiteEntity(
			id=None,
			rapport_visite_id=data_to_dict.get('rapport_visite_id', None),
			description=data_to_dict.get('description', None),
			gravite=data_to_dict.get('gravite', None),
			mesure_corretive=data_to_dict.get('mesure_corretive', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return non_conformite