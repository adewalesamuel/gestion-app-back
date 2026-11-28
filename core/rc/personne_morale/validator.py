from typing import Any

from ....schemas.rc.personne_morale import PersonneMoraleSchema
from .abstraction import IPersonneMoraleValidator
from .entity import PersonneMoraleEntity

class PersonneMoraleValidator(IPersonneMoraleValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = PersonneMoraleSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> PersonneMoraleEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		personne_morale = PersonneMoraleEntity(
			id=None,
			classification_id=data_to_dict.get('classification_id', None),
			type=data_to_dict.get('type', None),
			nomSociete=data_to_dict.get('nomSociete', None),
			formeJuridique=data_to_dict.get('formeJuridique', None),
			dateCreation=data_to_dict.get('dateCreation', None),
			siegeSocial=data_to_dict.get('siegeSocial', None),
			canalVHF=data_to_dict.get('canalVHF', None),
			portsActvites=data_to_dict.get('portsActvites', None),
			capitalSocial=data_to_dict.get('capitalSocial', None),
			partIvoirienne=data_to_dict.get('partIvoirienne', None),
			compteContribuable=data_to_dict.get('compteContribuable', None),
			actifs=data_to_dict.get('actifs', None),
			compteBancaires=data_to_dict.get('compteBancaires', None),
			partenaires=data_to_dict.get('partenaires', None),
			investissementPrevisionnels=data_to_dict.get('investissementPrevisionnels', None),
			representants=data_to_dict.get('representants', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return personne_morale