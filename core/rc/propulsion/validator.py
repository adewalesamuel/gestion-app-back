from typing import Any

from ....schemas.rc.propulsion import PropulsionSchema
from .abstraction import IPropulsionValidator
from .entity import PropulsionEntity

class PropulsionValidator(IPropulsionValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PropulsionSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PropulsionEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		propulsion = PropulsionEntity(
			id=None,
			typePropulsion=data_to_dict.get('typePropulsion', None),
			nombreMoteurs=data_to_dict.get('nombreMoteurs', None),
			puissanceTotale=data_to_dict.get('puissanceTotale', None),
			carburant=data_to_dict.get('carburant', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return propulsion