import dateutil
from datetime import datetime

from ....models.re.reglement import Reglement
from .abstraction import IReglementFactory
from .entity import ReglementEntity

class ReglementFactory(IReglementFactory):
	def __int__(self):
		pass

	def entity_to_model(self, reglement: ReglementEntity) -> Reglement:
		return Reglement(
			id=reglement.id,
			ordre_recette_id=reglement.ordre_recette_id,
			montant=reglement.montant,
			devise=reglement.devise,
			modeReglement=reglement.modeReglement,
			lieuPaiement=reglement.lieuPaiement,
			reference=reglement.reference,
			datePaiement=reglement.datePaiement,
			dateEnregistrement=reglement.dateEnregistrement,
			statut=reglement.statut,
			created_at=self.parse_str_to_date(reglement.created_at),
			updated_at=self.parse_str_to_date(reglement.updated_at),
			deleted_at=self.parse_str_to_date(reglement.deleted_at),
		)

	def model_to_entity(self, model: Reglement) -> ReglementEntity:
		return ReglementEntity(
			id=model.id,
			ordre_recette_id=model.ordre_recette_id,
			montant=model.montant,
			devise=model.devise,
			modeReglement=model.modeReglement,
			lieuPaiement=model.lieuPaiement,
			reference=model.reference,
			datePaiement=model.datePaiement,
			dateEnregistrement=model.dateEnregistrement,
			statut=model.statut,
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