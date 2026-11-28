import dateutil
from datetime import datetime

from ....models.in_.rapport_visite import RapportVisite
from .abstraction import IRapportVisiteFactory
from .entity import RapportVisiteEntity

class RapportVisiteFactory(IRapportVisiteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, rapport_visite: RapportVisiteEntity) -> RapportVisite:
		return RapportVisite(
			id=rapport_visite.id,
			visite_id=rapport_visite.visite_id,
			utilisateur_id=rapport_visite.utilisateur_id,
			date_rapport=rapport_visite.date_rapport,
			observations=rapport_visite.observations,
			url_document=rapport_visite.url_document,
			created_at=self.parse_str_to_date(rapport_visite.created_at),
			updated_at=self.parse_str_to_date(rapport_visite.updated_at),
			deleted_at=self.parse_str_to_date(rapport_visite.deleted_at),
		)

	def model_to_entity(self, model: RapportVisite) -> RapportVisiteEntity:
		return RapportVisiteEntity(
			id=model.id,
			visite_id=model.visite_id,
			utilisateur_id=model.utilisateur_id,
			date_rapport=model.date_rapport,
			observations=model.observations,
			url_document=model.url_document,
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