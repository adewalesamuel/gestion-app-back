import dateutil
from datetime import datetime

from ....models.in_.affectation_controle import AffectationControle
from .abstraction import IAffectationControleFactory
from .entity import AffectationControleEntity

class AffectationControleFactory(IAffectationControleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, affectation_controle: AffectationControleEntity) -> AffectationControle:
		return AffectationControle(
			id=affectation_controle.id,
			controle_id=affectation_controle.controle_id,
			utilisateur_id=affectation_controle.utilisateur_id,
			role=affectation_controle.role,
			created_at=self.parse_str_to_date(affectation_controle.created_at),
			updated_at=self.parse_str_to_date(affectation_controle.updated_at),
			deleted_at=self.parse_str_to_date(affectation_controle.deleted_at),
		)

	def model_to_entity(self, model: AffectationControle) -> AffectationControleEntity:
		return AffectationControleEntity(
			id=model.id,
			controle_id=model.controle_id,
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