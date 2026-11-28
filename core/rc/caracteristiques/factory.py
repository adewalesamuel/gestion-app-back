import dateutil
from datetime import datetime

from ....models.rc.caracteristiques import Caracteristiques
from .abstraction import ICaracteristiquesFactory
from .entity import CaracteristiquesEntity

class CaracteristiquesFactory(ICaracteristiquesFactory):
	def __int__(self):
		pass

	def entity_to_model(self, caracteristiques: CaracteristiquesEntity) -> Caracteristiques:
		return Caracteristiques(
			id=caracteristiques.id,
			longueurHorstTout=caracteristiques.longueurHorstTout,
			largeurHorsTout=caracteristiques.largeurHorsTout,
			tirantEau=caracteristiques.tirantEau,
			tonnageBrut=caracteristiques.tonnageBrut,
			tonnageNet=caracteristiques.tonnageNet,
			puissanceMoteur=caracteristiques.puissanceMoteur,
			created_at=self.parse_str_to_date(caracteristiques.created_at),
			updated_at=self.parse_str_to_date(caracteristiques.updated_at),
			deleted_at=self.parse_str_to_date(caracteristiques.deleted_at),
		)

	def model_to_entity(self, model: Caracteristiques) -> CaracteristiquesEntity:
		return CaracteristiquesEntity(
			id=model.id,
			longueurHorstTout=model.longueurHorstTout,
			largeurHorsTout=model.largeurHorsTout,
			tirantEau=model.tirantEau,
			tonnageBrut=model.tonnageBrut,
			tonnageNet=model.tonnageNet,
			puissanceMoteur=model.puissanceMoteur,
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