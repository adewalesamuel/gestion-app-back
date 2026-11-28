import dateutil
from datetime import datetime

from ....models.rc.coque import Coque
from .abstraction import ICoqueFactory
from .entity import CoqueEntity

class CoqueFactory(ICoqueFactory):
	def __int__(self):
		pass

	def entity_to_model(self, coque: CoqueEntity) -> Coque:
		return Coque(
			id=coque.id,
			materiau=coque.materiau,
			couleur=coque.couleur,
			nomnreCoques=coque.nomnreCoques,
			typeCoque=coque.typeCoque,
			dateProchaineInspection=coque.dateProchaineInspection,
			nature=coque.nature,
			passageASecAnnee=coque.passageASecAnnee,
			etatGeneral=coque.etatGeneral,
			assechement=coque.assechement,
			ouvertureEtanche=coque.ouvertureEtanche,
			created_at=self.parse_str_to_date(coque.created_at),
			updated_at=self.parse_str_to_date(coque.updated_at),
			deleted_at=self.parse_str_to_date(coque.deleted_at),
		)

	def model_to_entity(self, model: Coque) -> CoqueEntity:
		return CoqueEntity(
			id=model.id,
			materiau=model.materiau,
			couleur=model.couleur,
			nomnreCoques=model.nomnreCoques,
			typeCoque=model.typeCoque,
			dateProchaineInspection=model.dateProchaineInspection,
			nature=model.nature,
			passageASecAnnee=model.passageASecAnnee,
			etatGeneral=model.etatGeneral,
			assechement=model.assechement,
			ouvertureEtanche=model.ouvertureEtanche,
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