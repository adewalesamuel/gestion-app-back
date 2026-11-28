import dateutil
from datetime import datetime

from ....models.in_.dossier_permis import DossierPermis
from .abstraction import IDossierPermisFactory
from .entity import DossierPermisEntity

class DossierPermisFactory(IDossierPermisFactory):
	def __int__(self):
		pass

	def entity_to_model(self, dossier_permis: DossierPermisEntity) -> DossierPermis:
		return DossierPermis(
			id=dossier_permis.id,
			demande_permis_id=dossier_permis.demande_permis_id,
			eleve_id=dossier_permis.eleve_id,
			statut=dossier_permis.statut,
			created_at=self.parse_str_to_date(dossier_permis.created_at),
			updated_at=self.parse_str_to_date(dossier_permis.updated_at),
			deleted_at=self.parse_str_to_date(dossier_permis.deleted_at),
		)

	def model_to_entity(self, model: DossierPermis) -> DossierPermisEntity:
		return DossierPermisEntity(
			id=model.id,
			demande_permis_id=model.demande_permis_id,
			eleve_id=model.eleve_id,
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