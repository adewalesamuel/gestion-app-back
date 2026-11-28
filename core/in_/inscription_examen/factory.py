import dateutil
from datetime import datetime

from ....models.in_.inscription_examen import InscriptionExamen
from .abstraction import IInscriptionExamenFactory
from .entity import InscriptionExamenEntity

class InscriptionExamenFactory(IInscriptionExamenFactory):
	def __int__(self):
		pass

	def entity_to_model(self, inscription_examen: InscriptionExamenEntity) -> InscriptionExamen:
		return InscriptionExamen(
			id=inscription_examen.id,
			examen_id=inscription_examen.examen_id,
			dossier_permis_id=inscription_examen.dossier_permis_id,
			resultat=inscription_examen.resultat,
			created_at=self.parse_str_to_date(inscription_examen.created_at),
			updated_at=self.parse_str_to_date(inscription_examen.updated_at),
			deleted_at=self.parse_str_to_date(inscription_examen.deleted_at),
		)

	def model_to_entity(self, model: InscriptionExamen) -> InscriptionExamenEntity:
		return InscriptionExamenEntity(
			id=model.id,
			examen_id=model.examen_id,
			dossier_permis_id=model.dossier_permis_id,
			resultat=model.resultat,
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