import dateutil
from datetime import datetime

from ....models.in_.demande_visite import DemandeVisite
from .abstraction import IDemandeVisiteFactory
from .entity import DemandeVisiteEntity

class DemandeVisiteFactory(IDemandeVisiteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, demande_visite: DemandeVisiteEntity) -> DemandeVisite:
		return DemandeVisite(
			id=demande_visite.id,
			client_id=demande_visite.client_id,
			navire_id=demande_visite.navire_id,
			date_demande=demande_visite.date_demande,
			statut=demande_visite.statut,
			motif=demande_visite.motif,
			created_at=self.parse_str_to_date(demande_visite.created_at),
			updated_at=self.parse_str_to_date(demande_visite.updated_at),
			deleted_at=self.parse_str_to_date(demande_visite.deleted_at),
		)

	def model_to_entity(self, model: DemandeVisite) -> DemandeVisiteEntity:
		return DemandeVisiteEntity(
			id=model.id,
			client_id=model.client_id,
			navire_id=model.navire_id,
			date_demande=model.date_demande,
			statut=model.statut,
			motif=model.motif,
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