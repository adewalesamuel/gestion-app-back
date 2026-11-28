from typing import Any

from ....schemas.re.creance import CreanceSchema
from .abstraction import ICreanceValidator
from .entity import CreanceEntity

class CreanceValidator(ICreanceValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CreanceSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CreanceEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		creance = CreanceEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			numeroOrdre=data_to_dict.get('numeroOrdre', None),
			typeCreance=data_to_dict.get('typeCreance', None),
			montantInitial=data_to_dict.get('montantInitial', None),
			montantPaye=data_to_dict.get('montantPaye', None),
			montantRestant=data_to_dict.get('montantRestant', None),
			devise=data_to_dict.get('devise', None),
			dateEcheance=data_to_dict.get('dateEcheance', None),
			statut=data_to_dict.get('statut', None),
			dateCreation=data_to_dict.get('dateCreation', None),
			joursDeRetard=data_to_dict.get('joursDeRetard', None),
			tauxPaiement=data_to_dict.get('tauxPaiement', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return creance