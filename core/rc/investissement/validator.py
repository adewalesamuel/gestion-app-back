from typing import Any

from ....schemas.rc.investissement import InvestissementSchema
from .abstraction import IInvestissementValidator
from .entity import InvestissementEntity

class InvestissementValidator(IInvestissementValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = InvestissementSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> InvestissementEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		investissement = InvestissementEntity(
			id=None,
			typeInvestissement=data_to_dict.get('typeInvestissement', None),
			montantPrevu=data_to_dict.get('montantPrevu', None),
			datePrevisionnelle=data_to_dict.get('datePrevisionnelle', None),
			description=data_to_dict.get('description', None),
			annee=data_to_dict.get('annee', None),
			montantPrevisionnel=data_to_dict.get('montantPrevisionnel', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return investissement