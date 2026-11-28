import dateutil
from datetime import datetime

from ...models.demande import Demande
from .abstraction import IDemandeFactory
from .entity import DemandeEntity

class DemandeFactory(IDemandeFactory):
	def __int__(self):
		pass

	def entity_to_model(self, demande: DemandeEntity) -> Demande:
		return Demande(
			id=demande.id,
			demarche_id=demande.demarche_id,
			demande_id=demande.demande_id,
			step_id=demande.step_id,
			user_id=demande.user_id,
			code=demande.code,
			codeDemande=demande.codeDemande,
			title=demande.title,
			price=demande.price,
			status=demande.status,
			active=demande.active,
			position=demande.position,
			payment_id=demande.payment_id,
			created_at=self.parse_str_to_date(demande.created_at),
			updated_at=self.parse_str_to_date(demande.updated_at),
			deleted_at=self.parse_str_to_date(demande.deleted_at),
		)

	def model_to_entity(self, model: Demande) -> DemandeEntity:
		return DemandeEntity(
			id=model.id,
			demarche_id=model.demarche_id,
			demande_id=model.demande_id,
			step_id=model.step_id,
			user_id=model.user_id,
			code=model.code,
			codeDemande=model.codeDemande,
			title=model.title,
			price=model.price,
			status=model.status,
			active=model.active,
			position=model.position,
			payment_id=model.payment_id,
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