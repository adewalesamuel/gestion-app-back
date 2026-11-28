import dateutil
from datetime import datetime

from ....models.rc.personne_physique import PersonnePhysique
from .abstraction import IPersonnePhysiqueFactory
from .entity import PersonnePhysiqueEntity

class PersonnePhysiqueFactory(IPersonnePhysiqueFactory):
	def __int__(self):
		pass

	def entity_to_model(self, personne_physique: PersonnePhysiqueEntity) -> PersonnePhysique:
		return PersonnePhysique(
			id=personne_physique.id,
			classification_id=personne_physique.classification_id,
			type=personne_physique.type,
			nom=personne_physique.nom,
			prenoms=personne_physique.prenoms,
			dateNaissance=personne_physique.dateNaissance,
			lieuNaissance=personne_physique.lieuNaissance,
			nationalite=personne_physique.nationalite,
			filiation=personne_physique.filiation,
			numeroDocument=personne_physique.numeroDocument,
			natureDocument=personne_physique.natureDocument,
			groupeSanguin=personne_physique.groupeSanguin,
			visage=personne_physique.visage,
			yeux=personne_physique.yeux,
			taille=personne_physique.taille,
			poids=personne_physique.poids,
			signesParticuliers=personne_physique.signesParticuliers,
			contacts=personne_physique.contacts,
			adresse=personne_physique.adresse,
			created_at=self.parse_str_to_date(personne_physique.created_at),
			updated_at=self.parse_str_to_date(personne_physique.updated_at),
			deleted_at=self.parse_str_to_date(personne_physique.deleted_at),
		)

	def model_to_entity(self, model: PersonnePhysique) -> PersonnePhysiqueEntity:
		return PersonnePhysiqueEntity(
			id=model.id,
			classification_id=model.classification_id,
			type=model.type,
			nom=model.nom,
			prenoms=model.prenoms,
			dateNaissance=model.dateNaissance,
			lieuNaissance=model.lieuNaissance,
			nationalite=model.nationalite,
			filiation=model.filiation,
			numeroDocument=model.numeroDocument,
			natureDocument=model.natureDocument,
			groupeSanguin=model.groupeSanguin,
			visage=model.visage,
			yeux=model.yeux,
			taille=model.taille,
			poids=model.poids,
			signesParticuliers=model.signesParticuliers,
			contacts=model.contacts,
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