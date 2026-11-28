import dateutil
from datetime import datetime

from ....models.rc.investissement import Investissement
from .abstraction import IInvestissementFactory
from .entity import InvestissementEntity

class InvestissementFactory(IInvestissementFactory):
	def __int__(self):
		pass

	def entity_to_model(self, investissement: InvestissementEntity) -> Investissement:
		return Investissement(
			id=investissement.id,
			typeInvestissement=investissement.typeInvestissement,
			montantPrevu=investissement.montantPrevu,
			datePrevisionnelle=investissement.datePrevisionnelle,
			description=investissement.description,
			annee=investissement.annee,
			montantPrevisionnel=investissement.montantPrevisionnel,
			created_at=self.parse_str_to_date(investissement.created_at),
			updated_at=self.parse_str_to_date(investissement.updated_at),
			deleted_at=self.parse_str_to_date(investissement.deleted_at),
		)

	def model_to_entity(self, model: Investissement) -> InvestissementEntity:
		return InvestissementEntity(
			id=model.id,
			typeInvestissement=model.typeInvestissement,
			montantPrevu=model.montantPrevu,
			datePrevisionnelle=model.datePrevisionnelle,
			description=model.description,
			annee=model.annee,
			montantPrevisionnel=model.montantPrevisionnel,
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