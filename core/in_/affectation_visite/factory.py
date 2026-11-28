import dateutil
from datetime import datetime

from ....models.in_.affectation_visite import AffectationVisite
from .abstraction import IAffectationVisiteFactory
from .entity import AffectationVisiteEntity

class AffectationVisiteFactory(IAffectationVisiteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, affectation_visite: AffectationVisiteEntity) -> AffectationVisite:
		return AffectationVisite(
			id=affectation_visite.id,
			visite_id=affectation_visite.visite_id,
			utilisateur_id=affectation_visite.utilisateur_id,
			role=affectation_visite.role,
			created_at=self.parse_str_to_date(affectation_visite.created_at),
			updated_at=self.parse_str_to_date(affectation_visite.updated_at),
			deleted_at=self.parse_str_to_date(affectation_visite.deleted_at),
		)

	def model_to_entity(self, model: AffectationVisite) -> AffectationVisiteEntity:
		return AffectationVisiteEntity(
			id=model.id,
			visite_id=model.visite_id,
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