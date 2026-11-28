import dateutil
from datetime import datetime

from ....models.re.reclamation import Reclamation
from .abstraction import IReclamationFactory
from .entity import ReclamationEntity

class ReclamationFactory(IReclamationFactory):
	def __int__(self):
		pass

	def entity_to_model(self, reclamation: ReclamationEntity) -> Reclamation:
		return Reclamation(
			id=reclamation.id,
			ordre_recette_id=reclamation.ordre_recette_id,
			numeroReclamation=reclamation.numeroReclamation,
			numeroOrdre=reclamation.numeroOrdre,
			typeReclamation=reclamation.typeReclamation,
			criticite=reclamation.criticite,
			objet=reclamation.objet,
			description=reclamation.description,
			statut=reclamation.statut,
			dateCreation=reclamation.dateCreation,
			created_at=self.parse_str_to_date(reclamation.created_at),
			updated_at=self.parse_str_to_date(reclamation.updated_at),
			deleted_at=self.parse_str_to_date(reclamation.deleted_at),
		)

	def model_to_entity(self, model: Reclamation) -> ReclamationEntity:
		return ReclamationEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			numeroReclamation=model.numeroReclamation,
			numeroOrdre=model.numeroOrdre,
			typeReclamation=model.typeReclamation,
			criticite=model.criticite,
			objet=model.objet,
			description=model.description,
			statut=model.statut,
			dateCreation=model.dateCreation,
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