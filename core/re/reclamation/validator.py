from typing import Any

from ....schemas.re.reclamation import ReclamationSchema
from .abstraction import IReclamationValidator
from .entity import ReclamationEntity

class ReclamationValidator(IReclamationValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = ReclamationSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> ReclamationEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		reclamation = ReclamationEntity(
			id=None,
			ordre_recette_id=data_to_dict.get('ordre_recette_id', None),
			numeroReclamation=data_to_dict.get('numeroReclamation', None),
			numeroOrdre=data_to_dict.get('numeroOrdre', None),
			typeReclamation=data_to_dict.get('typeReclamation', None),
			criticite=data_to_dict.get('criticite', None),
			objet=data_to_dict.get('objet', None),
			description=data_to_dict.get('description', None),
			statut=data_to_dict.get('statut', None),
			dateCreation=data_to_dict.get('dateCreation', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return reclamation