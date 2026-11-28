import dateutil
from datetime import datetime

from ....models.in_.visite import Visite
from .abstraction import IVisiteFactory
from .entity import VisiteEntity

class VisiteFactory(IVisiteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, visite: VisiteEntity) -> Visite:
		return Visite(
			id=visite.id,
			demande_visite_id=visite.demande_visite_id,
			navire_id=visite.navire_id,
			date_visite=visite.date_visite,
			statut=visite.statut,
			motif=visite.motif,
			created_at=self.parse_str_to_date(visite.created_at),
			updated_at=self.parse_str_to_date(visite.updated_at),
			deleted_at=self.parse_str_to_date(visite.deleted_at),
		)

	def model_to_entity(self, model: Visite) -> VisiteEntity:
		return VisiteEntity(
			id=model.id,
			demande_visite_id=model.demande_visite_id,
			navire_id=model.navire_id,
			date_visite=model.date_visite,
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