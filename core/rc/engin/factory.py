import dateutil
from datetime import datetime

from ....models.rc.engin import Engin
from .abstraction import IEnginFactory
from .entity import EnginEntity

class EnginFactory(IEnginFactory):
	def __int__(self):
		pass

	def entity_to_model(self, engin: EnginEntity) -> Engin:
		return Engin(
			id=engin.id,
			classification_id=engin.classification_id,
			proprietaire_id=engin.proprietaire_id,
			operateur_id=engin.operateur_id,
			nom=engin.nom,
			type=engin.type,
			immatriculation=engin.immatriculation,
			dateImmatriculation=engin.dateImmatriculation,
			pavillon=engin.pavillon,
			portEnregistrement=engin.portEnregistrement,
			anneeConstruction=engin.anneeConstruction,
			lieuConstruction=engin.lieuConstruction,
			materiauxConstruction=engin.materiauxConstruction,
			membreEquipage=engin.membreEquipage,
			caracteristiques=engin.caracteristiques,
			coque=engin.coque,
			propulsion=engin.propulsion,
			documentsBord=engin.documentsBord,
			equipementsProtectionIncendie=engin.equipementsProtectionIncendie,
			navigation=engin.navigation,
			hygiene=engin.hygiene,
			created_at=self.parse_str_to_date(engin.created_at),
			updated_at=self.parse_str_to_date(engin.updated_at),
			deleted_at=self.parse_str_to_date(engin.deleted_at),
		)

	def model_to_entity(self, model: Engin) -> EnginEntity:
		return EnginEntity(
			id=model.id,
			classification_id=model.classification_id,
			proprietaire_id=model.proprietaire_id,
			operateur_id=model.operateur_id,
			nom=model.nom,
			type=model.type,
			immatriculation=model.immatriculation,
			dateImmatriculation=model.dateImmatriculation,
			pavillon=model.pavillon,
			portEnregistrement=model.portEnregistrement,
			anneeConstruction=model.anneeConstruction,
			lieuConstruction=model.lieuConstruction,
			materiauxConstruction=model.materiauxConstruction,
			membreEquipage=model.membreEquipage,
			caracteristiques=model.caracteristiques,
			coque=model.coque,
			propulsion=model.propulsion,
			documentsBord=model.documentsBord,
			equipementsProtectionIncendie=model.equipementsProtectionIncendie,
			navigation=model.navigation,
			hygiene=model.hygiene,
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