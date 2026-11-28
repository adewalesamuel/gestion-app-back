import dateutil
from datetime import datetime

from ....models.in_.examen import Examen
from .abstraction import IExamenFactory
from .entity import ExamenEntity

class ExamenFactory(IExamenFactory):
	def __int__(self):
		pass

	def entity_to_model(self, examen: ExamenEntity) -> Examen:
		return Examen(
			id=examen.id,
			demande_permis_id=examen.demande_permis_id,
			type=examen.type,
			date_examen=examen.date_examen,
			lieu=examen.lieu,
			statut=examen.statut,
			created_at=self.parse_str_to_date(examen.created_at),
			updated_at=self.parse_str_to_date(examen.updated_at),
			deleted_at=self.parse_str_to_date(examen.deleted_at),
		)

	def model_to_entity(self, model: Examen) -> ExamenEntity:
		return ExamenEntity(
			id=model.id,
			demande_permis_id=model.demande_permis_id,
			type=model.type,
			date_examen=model.date_examen,
			lieu=model.lieu,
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