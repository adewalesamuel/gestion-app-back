import dateutil
from datetime import datetime

from ....models.in_.demande_permis import DemandePermis
from .abstraction import IDemandePermisFactory
from .entity import DemandePermisEntity

class DemandePermisFactory(IDemandePermisFactory):
	def __int__(self):
		pass

	def entity_to_model(self, demande_permis: DemandePermisEntity) -> DemandePermis:
		return DemandePermis(
			id=demande_permis.id,
			client_id=demande_permis.client_id,
			date_demande=demande_permis.date_demande,
			statut=demande_permis.statut,
			motif=demande_permis.motif,
			created_at=self.parse_str_to_date(demande_permis.created_at),
			updated_at=self.parse_str_to_date(demande_permis.updated_at),
			deleted_at=self.parse_str_to_date(demande_permis.deleted_at),
		)

	def model_to_entity(self, model: DemandePermis) -> DemandePermisEntity:
		return DemandePermisEntity(
			id=model.id,
			client_id=model.client_id,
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