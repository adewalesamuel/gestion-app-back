import dateutil
from datetime import datetime

from ....models.rc.personne_morale import PersonneMorale
from .abstraction import IPersonneMoraleFactory
from .entity import PersonneMoraleEntity

class PersonneMoraleFactory(IPersonneMoraleFactory):
	def __int__(self):
		pass

	def entity_to_model(self, personne_morale: PersonneMoraleEntity) -> PersonneMorale:
		return PersonneMorale(
			id=personne_morale.id,
			classification_id=personne_morale.classification_id,
			type=personne_morale.type,
			nomSociete=personne_morale.nomSociete,
			formeJuridique=personne_morale.formeJuridique,
			dateCreation=personne_morale.dateCreation,
			siegeSocial=personne_morale.siegeSocial,
			canalVHF=personne_morale.canalVHF,
			portsActvites=personne_morale.portsActvites,
			capitalSocial=personne_morale.capitalSocial,
			partIvoirienne=personne_morale.partIvoirienne,
			compteContribuable=personne_morale.compteContribuable,
			actifs=personne_morale.actifs,
			compteBancaires=personne_morale.compteBancaires,
			partenaires=personne_morale.partenaires,
			investissementPrevisionnels=personne_morale.investissementPrevisionnels,
			representants=personne_morale.representants,
			created_at=self.parse_str_to_date(personne_morale.created_at),
			updated_at=self.parse_str_to_date(personne_morale.updated_at),
			deleted_at=self.parse_str_to_date(personne_morale.deleted_at),
		)

	def model_to_entity(self, model: PersonneMorale) -> PersonneMoraleEntity:
		return PersonneMoraleEntity(
			id=model.id,
			classification_id=model.classification_id,
			type=model.type,
			nomSociete=model.nomSociete,
			formeJuridique=model.formeJuridique,
			dateCreation=model.dateCreation,
			siegeSocial=model.siegeSocial,
			canalVHF=model.canalVHF,
			portsActvites=model.portsActvites,
			capitalSocial=model.capitalSocial,
			partIvoirienne=model.partIvoirienne,
			compteContribuable=model.compteContribuable,
			actifs=model.actifs,
			compteBancaires=model.compteBancaires,
			partenaires=model.partenaires,
			investissementPrevisionnels=model.investissementPrevisionnels,
			representants=model.representants,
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