from typing import Any

from ....schemas.re.reglement import ReglementSchema
from .abstraction import IReglementValidator
from .entity import ReglementEntity

class ReglementValidator(IReglementValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ReglementSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ReglementEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		reglement = ReglementEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			montant=data_to_dict.get('montant', None),
			devise=data_to_dict.get('devise', None),
			modeReglement=data_to_dict.get('modeReglement', None),
			lieuPaiement=data_to_dict.get('lieuPaiement', None),
			reference=data_to_dict.get('reference', None),
			datePaiement=data_to_dict.get('datePaiement', None),
			dateEnregistrement=data_to_dict.get('dateEnregistrement', None),
			statut=data_to_dict.get('statut', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return reglement