import dateutil
from datetime import datetime

from ....models.in_.affectation_examen import AffectationExamen
from .abstraction import IAffectationExamenFactory
from .entity import AffectationExamenEntity

class AffectationExamenFactory(IAffectationExamenFactory):
	def __int__(self):
		pass

	def entity_to_model(self, affectation_examen: AffectationExamenEntity) -> AffectationExamen:
		return AffectationExamen(
			id=affectation_examen.id,
			examen_id=affectation_examen.examen_id,
			utilisateur_id=affectation_examen.utilisateur_id,
			role=affectation_examen.role,
			created_at=self.parse_str_to_date(affectation_examen.created_at),
			updated_at=self.parse_str_to_date(affectation_examen.updated_at),
			deleted_at=self.parse_str_to_date(affectation_examen.deleted_at),
		)

	def model_to_entity(self, model: AffectationExamen) -> AffectationExamenEntity:
		return AffectationExamenEntity(
			id=model.id,
			examen_id=model.examen_id,
			utilisateur_id=model.utilisateur_id,
			role=model.role,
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