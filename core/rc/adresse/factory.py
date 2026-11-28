import dateutil
from datetime import datetime

from ....models.rc.adresse import Adresse
from .abstraction import IAdresseFactory
from .entity import AdresseEntity

class AdresseFactory(IAdresseFactory):
	def __int__(self):
		pass

	def entity_to_model(self, adresse: AdresseEntity) -> Adresse:
		return Adresse(
			id=adresse.id,
			rue=adresse.rue,
			numero=adresse.numero,
			immeuble=adresse.immeuble,
			etage=adresse.etage,
			porte=adresse.porte,
			commune=adresse.commune,
			quartier=adresse.quartier,
			ville=adresse.ville,
			codePostal=adresse.codePostal,
			pays=adresse.pays,
			created_at=self.parse_str_to_date(adresse.created_at),
			updated_at=self.parse_str_to_date(adresse.updated_at),
			deleted_at=self.parse_str_to_date(adresse.deleted_at),
		)

	def model_to_entity(self, model: Adresse) -> AdresseEntity:
		return AdresseEntity(
			id=model.id,
			rue=model.rue,
			numero=model.numero,
			immeuble=model.immeuble,
			etage=model.etage,
			porte=model.porte,
			commune=model.commune,
			quartier=model.quartier,
			ville=model.ville,
			codePostal=model.codePostal,
			pays=model.pays,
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