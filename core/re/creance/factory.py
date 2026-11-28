import dateutil
from datetime import datetime

from ....models.re.creance import Creance
from .abstraction import ICreanceFactory
from .entity import CreanceEntity

class CreanceFactory(ICreanceFactory):
	def __int__(self):
		pass

	def entity_to_model(self, creance: CreanceEntity) -> Creance:
		return Creance(
			id=creance.id,
			ordre_recette_id=creance.ordre_recette_id,
			numeroOrdre=creance.numeroOrdre,
			typeCreance=creance.typeCreance,
			montantInitial=creance.montantInitial,
			montantPaye=creance.montantPaye,
			montantRestant=creance.montantRestant,
			devise=creance.devise,
			dateEcheance=creance.dateEcheance,
			statut=creance.statut,
			dateCreation=creance.dateCreation,
			joursDeRetard=creance.joursDeRetard,
			tauxPaiement=creance.tauxPaiement,
			created_at=self.parse_str_to_date(creance.created_at),
			updated_at=self.parse_str_to_date(creance.updated_at),
			deleted_at=self.parse_str_to_date(creance.deleted_at),
		)

	def model_to_entity(self, model: Creance) -> CreanceEntity:
		return CreanceEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			numeroOrdre=model.numeroOrdre,
			typeCreance=model.typeCreance,
			montantInitial=model.montantInitial,
			montantPaye=model.montantPaye,
			montantRestant=model.montantRestant,
			devise=model.devise,
			dateEcheance=model.dateEcheance,
			statut=model.statut,
			dateCreation=model.dateCreation,
			joursDeRetard=model.joursDeRetard,
			tauxPaiement=model.tauxPaiement,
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