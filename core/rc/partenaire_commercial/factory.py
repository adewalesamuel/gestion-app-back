import dateutil
from datetime import datetime

from ....models.rc.partenaire_commercial import PartenaireCommercial
from .abstraction import IPartenaireCommercialFactory
from .entity import PartenaireCommercialEntity

class PartenaireCommercialFactory(IPartenaireCommercialFactory):
	def __int__(self):
		pass

	def entity_to_model(self, partenaire_commercial: PartenaireCommercialEntity) -> PartenaireCommercial:
		return PartenaireCommercial(
			id=partenaire_commercial.id,
			nom=partenaire_commercial.nom,
			typeActivite=partenaire_commercial.typeActivite,
			nationalite=partenaire_commercial.nationalite,
			naturePartenariat=partenaire_commercial.naturePartenariat,
			adresse=partenaire_commercial.adresse,
			created_at=self.parse_str_to_date(partenaire_commercial.created_at),
			updated_at=self.parse_str_to_date(partenaire_commercial.updated_at),
			deleted_at=self.parse_str_to_date(partenaire_commercial.deleted_at),
		)

	def model_to_entity(self, model: PartenaireCommercial) -> PartenaireCommercialEntity:
		return PartenaireCommercialEntity(
			id=model.id,
			nom=model.nom,
			typeActivite=model.typeActivite,
			nationalite=model.nationalite,
			naturePartenariat=model.naturePartenariat,
			adresse=model.adresse,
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