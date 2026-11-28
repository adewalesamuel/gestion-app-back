from typing import Any

from ...schemas.demande import DemandeSchema
from .abstraction import IDemandeValidator
from .entity import DemandeEntity

class DemandeValidator(IDemandeValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DemandeSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DemandeEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		demande = DemandeEntity(
			id=None,
			demarche_id=data_to_dict.get('demarche_id', None),
			demande_id=data_to_dict.get('demande_id', None),
			step_id=data_to_dict.get('step_id', None),
			user_id=data_to_dict.get('user_id', None),
			code=data_to_dict.get('code', None),
			codeDemande=data_to_dict.get('codeDemande', None),
			title=data_to_dict.get('title', None),
			price=data_to_dict.get('price', None),
			status=data_to_dict.get('status', None),
			active=data_to_dict.get('active', None),
			position=data_to_dict.get('position', None),
			payment_id=data_to_dict.get('payment_id', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return demande