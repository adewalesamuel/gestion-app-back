import dateutil
from datetime import datetime

from ....models.rc.actif import Actif
from .abstraction import IActifFactory
from .entity import ActifEntity

class ActifFactory(IActifFactory):
	def __int__(self):
		pass

	def entity_to_model(self, actif: ActifEntity) -> Actif:
		return Actif(
			id=actif.id,
			typeActif=actif.typeActif,
			description=actif.description,
			valeur=actif.valeur,
			dateAcquisition=actif.dateAcquisition,
			categorie=actif.categorie,
			designation=actif.designation,
			propriete=actif.propriete,
			nombre=actif.nombre,
			situationGeographique=actif.situationGeographique,
			capaciteSuperficie=actif.capaciteSuperficie,
			piecesJustificatives=actif.piecesJustificatives,
			created_at=self.parse_str_to_date(actif.created_at),
			updated_at=self.parse_str_to_date(actif.updated_at),
			deleted_at=self.parse_str_to_date(actif.deleted_at),
		)

	def model_to_entity(self, model: Actif) -> ActifEntity:
		return ActifEntity(
			id=model.id,
			typeActif=model.typeActif,
			description=model.description,
			valeur=model.valeur,
			dateAcquisition=model.dateAcquisition,
			categorie=model.categorie,
			designation=model.designation,
			propriete=model.propriete,
			nombre=model.nombre,
			situationGeographique=model.situationGeographique,
			capaciteSuperficie=model.capaciteSuperficie,
			piecesJustificatives=model.piecesJustificatives,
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