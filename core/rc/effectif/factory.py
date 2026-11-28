import dateutil
from datetime import datetime

from ....models.rc.effectif import Effectif
from .abstraction import IEffectifFactory
from .entity import EffectifEntity

class EffectifFactory(IEffectifFactory):
	def __int__(self):
		pass

	def entity_to_model(self, effectif: EffectifEntity) -> Effectif:
		return Effectif(
			id=effectif.id,
			annee=effectif.annee,
			parCategorie=effectif.parCategorie,
			total=effectif.total,
			nationalites=effectif.nationalites,
			previsionnel=effectif.previsionnel,
			created_at=self.parse_str_to_date(effectif.created_at),
			updated_at=self.parse_str_to_date(effectif.updated_at),
			deleted_at=self.parse_str_to_date(effectif.deleted_at),
		)

	def model_to_entity(self, model: Effectif) -> EffectifEntity:
		return EffectifEntity(
			id=model.id,
			annee=model.annee,
			parCategorie=model.parCategorie,
			total=model.total,
			nationalites=model.nationalites,
			previsionnel=model.previsionnel,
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