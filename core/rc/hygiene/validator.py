from typing import Any

from ....schemas.rc.hygiene import HygieneSchema
from .abstraction import IHygieneValidator
from .entity import HygieneEntity

class HygieneValidator(IHygieneValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = HygieneSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> HygieneEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		hygiene = HygieneEntity(
			id=None,
			nombreToilettes=data_to_dict.get('nombreToilettes', None),
			systemeEauPotable=data_to_dict.get('systemeEauPotable', None),
			capaciteReservoirEau=data_to_dict.get('capaciteReservoirEau', None),
			systemeEauxUsees=data_to_dict.get('systemeEauxUsees', None),
			systemeVentilation=data_to_dict.get('systemeVentilation', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return hygiene