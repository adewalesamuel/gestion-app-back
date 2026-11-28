import dateutil
from datetime import datetime

from ....models.rc.compte_bancaire import CompteBancaire
from .abstraction import ICompteBancaireFactory
from .entity import CompteBancaireEntity

class CompteBancaireFactory(ICompteBancaireFactory):
	def __int__(self):
		pass

	def entity_to_model(self, compte_bancaire: CompteBancaireEntity) -> CompteBancaire:
		return CompteBancaire(
			id=compte_bancaire.id,
			numeroCompte=compte_bancaire.numeroCompte,
			nomBanque=compte_bancaire.nomBanque,
			codeBanque=compte_bancaire.codeBanque,
			rib=compte_bancaire.rib,
			created_at=self.parse_str_to_date(compte_bancaire.created_at),
			updated_at=self.parse_str_to_date(compte_bancaire.updated_at),
			deleted_at=self.parse_str_to_date(compte_bancaire.deleted_at),
		)

	def model_to_entity(self, model: CompteBancaire) -> CompteBancaireEntity:
		return CompteBancaireEntity(
			id=model.id,
			numeroCompte=model.numeroCompte,
			nomBanque=model.nomBanque,
			codeBanque=model.codeBanque,
			rib=model.rib,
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