import dateutil
from datetime import datetime

from ....models.rc.masse_salariale import MasseSalariale
from .abstraction import IMasseSalarialeFactory
from .entity import MasseSalarialeEntity

class MasseSalarialeFactory(IMasseSalarialeFactory):
	def __int__(self):
		pass

	def entity_to_model(self, masse_salariale: MasseSalarialeEntity) -> MasseSalariale:
		return MasseSalariale(
			id=masse_salariale.id,
			annee=masse_salariale.annee,
			administratif=masse_salariale.administratif,
			technique=masse_salariale.technique,
			autres=masse_salariale.autres,
			total=masse_salariale.total,
			created_at=self.parse_str_to_date(masse_salariale.created_at),
			updated_at=self.parse_str_to_date(masse_salariale.updated_at),
			deleted_at=self.parse_str_to_date(masse_salariale.deleted_at),
		)

	def model_to_entity(self, model: MasseSalariale) -> MasseSalarialeEntity:
		return MasseSalarialeEntity(
			id=model.id,
			annee=model.annee,
			administratif=model.administratif,
			technique=model.technique,
			autres=model.autres,
			total=model.total,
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