from typing import Any

from ....schemas.gu.demandestep import DemandeStepSchema
from .abstraction import IDemandeStepValidator
from .entity import DemandeStepEntity

class DemandeStepValidator(IDemandeStepValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DemandeStepSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DemandeStepEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		demandestep = DemandeStepEntity(
			id=None,
			demande_id=data_to_dict.get('demande_id', None),
			title=data_to_dict.get('title', None),
			position=data_to_dict.get('position', None),
			comment=data_to_dict.get('comment', None),
			active=data_to_dict.get('active', None),
			status=data_to_dict.get('status', None),
			endDate=data_to_dict.get('endDate', None),
			conditionValidation=data_to_dict.get('conditionValidation', None),
			isOrderRecette=data_to_dict.get('isOrderRecette', None),
			isOrderRecettePayment=data_to_dict.get('isOrderRecettePayment', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return demandestep