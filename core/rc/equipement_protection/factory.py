import dateutil
from datetime import datetime

from ....models.rc.equipement_protection import EquipementProtection
from .abstraction import IEquipementProtectionFactory
from .entity import EquipementProtectionEntity

class EquipementProtectionFactory(IEquipementProtectionFactory):
	def __int__(self):
		pass

	def entity_to_model(self, equipement_protection: EquipementProtectionEntity) -> EquipementProtection:
		return EquipementProtection(
			id=equipement_protection.id,
			typeEquipement=equipement_protection.typeEquipement,
			marque=equipement_protection.marque,
			modele=equipement_protection.modele,
			dateFabrication=equipement_protection.dateFabrication,
			dateDerniereVerification=equipement_protection.dateDerniereVerification,
			dateProchaineVerification=equipement_protection.dateProchaineVerification,
			created_at=self.parse_str_to_date(equipement_protection.created_at),
			updated_at=self.parse_str_to_date(equipement_protection.updated_at),
			deleted_at=self.parse_str_to_date(equipement_protection.deleted_at),
		)

	def model_to_entity(self, model: EquipementProtection) -> EquipementProtectionEntity:
		return EquipementProtectionEntity(
			id=model.id,
			typeEquipement=model.typeEquipement,
			marque=model.marque,
			modele=model.modele,
			dateFabrication=model.dateFabrication,
			dateDerniereVerification=model.dateDerniereVerification,
			dateProchaineVerification=model.dateProchaineVerification,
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