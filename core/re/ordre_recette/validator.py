from typing import Any

from ....schemas.re.ordre_recette import OrdreRecetteSchema
from .abstraction import IOrdreRecetteValidator
from .entity import OrdreRecetteEntity

class OrdreRecetteValidator(IOrdreRecetteValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = OrdreRecetteSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> OrdreRecetteEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		ordre_recette = OrdreRecetteEntity(
			id=None,
			nomContribuable=data_to_dict.get('nomContribuable', None),
			typeContribuable=data_to_dict.get('typeContribuable', None),
			emailContribuable=data_to_dict.get('emailContribuable', None),
			telephoneContribuable=data_to_dict.get('telephoneContribuable', None),
			natureRecette=data_to_dict.get('natureRecette', None),
			montantTotal=data_to_dict.get('montantTotal', None),
			montantPaye=data_to_dict.get('montantPaye', None),
			montantRestant=data_to_dict.get('montantRestant', None),
			devise=data_to_dict.get('devise', None),
			dateEcheance=data_to_dict.get('dateEcheance', None),
			statut=data_to_dict.get('statut', None),
			dateCreation=data_to_dict.get('dateCreation', None),
			dateValidation=data_to_dict.get('dateValidation', None),
			source=data_to_dict.get('source', None),
			referenceDemandeSource=data_to_dict.get('referenceDemandeSource', None),
			creeParUtilisateur=data_to_dict.get('creeParUtilisateur', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return ordre_recette