import dateutil
from datetime import datetime

from ....models.in_.permis import Permis
from .abstraction import IPermisFactory
from .entity import PermisEntity

class PermisFactory(IPermisFactory):
	def __int__(self):
		pass

	def entity_to_model(self, permis: PermisEntity) -> Permis:
		return Permis(
			id=permis.id,
			dossier_permis_id=permis.dossier_permis_id,
			examen_id=permis.examen_id,
			type=permis.type,
			date_delivrance=permis.date_delivrance,
			date_expiration=permis.date_expiration,
			statut=permis.statut,
			created_at=self.parse_str_to_date(permis.created_at),
			updated_at=self.parse_str_to_date(permis.updated_at),
			deleted_at=self.parse_str_to_date(permis.deleted_at),
		)

	def model_to_entity(self, model: Permis) -> PermisEntity:
		return PermisEntity(
			id=model.id,
			dossier_permis_id=model.dossier_permis_id,
			examen_id=model.examen_id,
			type=model.type,
			date_delivrance=model.date_delivrance,
			date_expiration=model.date_expiration,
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