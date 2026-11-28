from typing import Any

from ....schemas.rc.compte_bancaire import CompteBancaireSchema
from .abstraction import ICompteBancaireValidator
from .entity import CompteBancaireEntity

class CompteBancaireValidator(ICompteBancaireValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CompteBancaireSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CompteBancaireEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		compte_bancaire = CompteBancaireEntity(
			id=None,
			numeroCompte=data_to_dict.get('numeroCompte', None),
			nomBanque=data_to_dict.get('nomBanque', None),
			codeBanque=data_to_dict.get('codeBanque', None),
			rib=data_to_dict.get('rib', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return compte_bancaire