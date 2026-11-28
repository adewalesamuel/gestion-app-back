from typing import Any

from ....schemas.rc.personne import PersonneSchema
from .abstraction import IPersonneValidator
from .entity import PersonneEntity

class PersonneValidator(IPersonneValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PersonneSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PersonneEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		personne = PersonneEntity(
			id=None,
			classification_id=data_to_dict.get('classification_id', None),
			type=data_to_dict.get('type', None),
			nom=data_to_dict.get('nom', None),
			prenoms=data_to_dict.get('prenoms', None),
			dateNaissance=data_to_dict.get('dateNaissance', None),
			lieuNaissance=data_to_dict.get('lieuNaissance', None),
			nationalite=data_to_dict.get('nationalite', None),
			filiation=data_to_dict.get('filiation', None),
			contacts=data_to_dict.get('contacts', None),
			adresse=data_to_dict.get('adresse', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return personne