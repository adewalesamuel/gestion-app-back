from typing import Any

from ....schemas.rc.personne_physique import PersonnePhysiqueSchema
from .abstraction import IPersonnePhysiqueValidator
from .entity import PersonnePhysiqueEntity

class PersonnePhysiqueValidator(IPersonnePhysiqueValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PersonnePhysiqueSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PersonnePhysiqueEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		personne_physique = PersonnePhysiqueEntity(
			id=None,
			classification_id=data_to_dict.get('classification_id', None),
			type=data_to_dict.get('type', None),
			nom=data_to_dict.get('nom', None),
			prenoms=data_to_dict.get('prenoms', None),
			dateNaissance=data_to_dict.get('dateNaissance', None),
			lieuNaissance=data_to_dict.get('lieuNaissance', None),
			nationalite=data_to_dict.get('nationalite', None),
			filiation=data_to_dict.get('filiation', None),
			numeroDocument=data_to_dict.get('numeroDocument', None),
			natureDocument=data_to_dict.get('natureDocument', None),
			groupeSanguin=data_to_dict.get('groupeSanguin', None),
			visage=data_to_dict.get('visage', None),
			yeux=data_to_dict.get('yeux', None),
			taille=data_to_dict.get('taille', None),
			poids=data_to_dict.get('poids', None),
			signesParticuliers=data_to_dict.get('signesParticuliers', None),
			contacts=data_to_dict.get('contacts', None),
			adresse=data_to_dict.get('adresse', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return personne_physique