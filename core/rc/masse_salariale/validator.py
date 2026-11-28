from typing import Any

from ....schemas.rc.masse_salariale import MasseSalarialeSchema
from .abstraction import IMasseSalarialeValidator
from .entity import MasseSalarialeEntity

class MasseSalarialeValidator(IMasseSalarialeValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = MasseSalarialeSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> MasseSalarialeEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		masse_salariale = MasseSalarialeEntity(
			id=None,
			annee=data_to_dict.get('annee', None),
			administratif=data_to_dict.get('administratif', None),
			technique=data_to_dict.get('technique', None),
			autres=data_to_dict.get('autres', None),
			total=data_to_dict.get('total', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return masse_salariale