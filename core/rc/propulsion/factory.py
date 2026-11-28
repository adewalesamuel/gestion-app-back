import dateutil
from datetime import datetime

from ....models.rc.propulsion import Propulsion
from .abstraction import IPropulsionFactory
from .entity import PropulsionEntity

class PropulsionFactory(IPropulsionFactory):
	def __int__(self):
		pass

	def entity_to_model(self, propulsion: PropulsionEntity) -> Propulsion:
		return Propulsion(
			id=propulsion.id,
			typePropulsion=propulsion.typePropulsion,
			nombreMoteurs=propulsion.nombreMoteurs,
			puissanceTotale=propulsion.puissanceTotale,
			carburant=propulsion.carburant,
			created_at=self.parse_str_to_date(propulsion.created_at),
			updated_at=self.parse_str_to_date(propulsion.updated_at),
			deleted_at=self.parse_str_to_date(propulsion.deleted_at),
		)

	def model_to_entity(self, model: Propulsion) -> PropulsionEntity:
		return PropulsionEntity(
			id=model.id,
			typePropulsion=model.typePropulsion,
			nombreMoteurs=model.nombreMoteurs,
			puissanceTotale=model.puissanceTotale,
			carburant=model.carburant,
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