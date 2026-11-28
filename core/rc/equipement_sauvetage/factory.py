import dateutil
from datetime import datetime

from ....models.rc.equipement_sauvetage import EquipementSauvetage
from .abstraction import IEquipementSauvetageFactory
from .entity import EquipementSauvetageEntity

class EquipementSauvetageFactory(IEquipementSauvetageFactory):
	def __int__(self):
		pass

	def entity_to_model(self, equipement_sauvetage: EquipementSauvetageEntity) -> EquipementSauvetage:
		return EquipementSauvetage(
			id=equipement_sauvetage.id,
			typeEquipement=equipement_sauvetage.typeEquipement,
			quantite=equipement_sauvetage.quantite,
			marque=equipement_sauvetage.marque,
			modele=equipement_sauvetage.modele,
			dateFabrication=equipement_sauvetage.dateFabrication,
			dateDerniereVerification=equipement_sauvetage.dateDerniereVerification,
			created_at=self.parse_str_to_date(equipement_sauvetage.created_at),
			updated_at=self.parse_str_to_date(equipement_sauvetage.updated_at),
			deleted_at=self.parse_str_to_date(equipement_sauvetage.deleted_at),
		)

	def model_to_entity(self, model: EquipementSauvetage) -> EquipementSauvetageEntity:
		return EquipementSauvetageEntity(
			id=model.id,
			typeEquipement=model.typeEquipement,
			quantite=model.quantite,
			marque=model.marque,
			modele=model.modele,
			dateFabrication=model.dateFabrication,
			dateDerniereVerification=model.dateDerniereVerification,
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