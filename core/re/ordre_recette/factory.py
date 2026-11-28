import dateutil
from datetime import datetime

from ....models.re.ordre_recette import OrdreRecette
from .abstraction import IOrdreRecetteFactory
from .entity import OrdreRecetteEntity

class OrdreRecetteFactory(IOrdreRecetteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, ordre_recette: OrdreRecetteEntity) -> OrdreRecette:
		return OrdreRecette(
			id=ordre_recette.id,
			nomContribuable=ordre_recette.nomContribuable,
			typeContribuable=ordre_recette.typeContribuable,
			emailContribuable=ordre_recette.emailContribuable,
			telephoneContribuable=ordre_recette.telephoneContribuable,
			natureRecette=ordre_recette.natureRecette,
			montantTotal=ordre_recette.montantTotal,
			montantPaye=ordre_recette.montantPaye,
			montantRestant=ordre_recette.montantRestant,
			devise=ordre_recette.devise,
			dateEcheance=ordre_recette.dateEcheance,
			statut=ordre_recette.statut,
			dateCreation=ordre_recette.dateCreation,
			dateValidation=ordre_recette.dateValidation,
			source=ordre_recette.source,
			referenceDemandeSource=ordre_recette.referenceDemandeSource,
			creeParUtilisateur=ordre_recette.creeParUtilisateur,
			created_at=self.parse_str_to_date(ordre_recette.created_at),
			updated_at=self.parse_str_to_date(ordre_recette.updated_at),
			deleted_at=self.parse_str_to_date(ordre_recette.deleted_at),
		)

	def model_to_entity(self, model: OrdreRecette) -> OrdreRecetteEntity:
		return OrdreRecetteEntity(
			id=model.id,
			nomContribuable=model.nomContribuable,
			typeContribuable=model.typeContribuable,
			emailContribuable=model.emailContribuable,
			telephoneContribuable=model.telephoneContribuable,
			natureRecette=model.natureRecette,
			montantTotal=model.montantTotal,
			montantPaye=model.montantPaye,
			montantRestant=model.montantRestant,
			devise=model.devise,
			dateEcheance=model.dateEcheance,
			statut=model.statut,
			dateCreation=model.dateCreation,
			dateValidation=model.dateValidation,
			source=model.source,
			referenceDemandeSource=model.referenceDemandeSource,
			creeParUtilisateur=model.creeParUtilisateur,
			created_at=model.created_at.__str__(),
			updated_at=model.updated_at.__str__(),
			deleted_at=model.deleted_at.__str__(),
		)

	def parse_str_to_date(self, date: str | None) -> datetime | None:
		if date is None: return None
		try:
			return dateutil.parser.parse(date)
		except dateutil.parser._parser.ParserError:
			return None