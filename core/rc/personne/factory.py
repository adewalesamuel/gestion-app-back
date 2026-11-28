import dateutil
from datetime import datetime

from ....models.rc.personne import Personne
from .abstraction import IPersonneFactory
from .entity import PersonneEntity

class PersonneFactory(IPersonneFactory):
	def __int__(self):
		pass

	def entity_to_model(self, personne: PersonneEntity) -> Personne:
		return Personne(
			id=personne.id,
			classification_id=personne.classification_id,
			type=personne.type,
			nom=personne.nom,
			prenoms=personne.prenoms,
			dateNaissance=personne.dateNaissance,
			lieuNaissance=personne.lieuNaissance,
			nationalite=personne.nationalite,
			filiation=personne.filiation,
			contacts=personne.contacts,
			adresse=personne.adresse,
			created_at=self.parse_str_to_date(personne.created_at),
			updated_at=self.parse_str_to_date(personne.updated_at),
			deleted_at=self.parse_str_to_date(personne.deleted_at),
		)

	def model_to_entity(self, model: Personne) -> PersonneEntity:
		return PersonneEntity(
			id=model.id,
			classification_id=model.classification_id,
			type=model.type,
			nom=model.nom,
			prenoms=model.prenoms,
			dateNaissance=model.dateNaissance,
			lieuNaissance=model.lieuNaissance,
			nationalite=model.nationalite,
			filiation=model.filiation,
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