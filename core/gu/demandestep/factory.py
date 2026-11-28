import dateutil
from datetime import datetime

from ....models.gu.demandestep import DemandeStep
from .abstraction import IDemandeStepFactory
from .entity import DemandeStepEntity

class DemandeStepFactory(IDemandeStepFactory):
	def __int__(self):
		pass

	def entity_to_model(self, demandestep: DemandeStepEntity) -> DemandeStep:
		return DemandeStep(
			id=demandestep.id,
			demande_id=demandestep.demande_id,
			title=demandestep.title,
			position=demandestep.position,
			comment=demandestep.comment,
			active=demandestep.active,
			status=demandestep.status,
			endDate=demandestep.endDate,
			conditionValidation=demandestep.conditionValidation,
			isOrderRecette=demandestep.isOrderRecette,
			isOrderRecettePayment=demandestep.isOrderRecettePayment,
			created_at=self.parse_str_to_date(demandestep.created_at),
			updated_at=self.parse_str_to_date(demandestep.updated_at),
			deleted_at=self.parse_str_to_date(demandestep.deleted_at),
		)

	def model_to_entity(self, model: DemandeStep) -> DemandeStepEntity:
		return DemandeStepEntity(
			id=model.id,
			demande_id=model.demande_id,
			title=model.title,
			position=model.position,
			comment=model.comment,
			active=model.active,
			status=model.status,
			endDate=model.endDate,
			conditionValidation=model.conditionValidation,
			isOrderRecette=model.isOrderRecette,
			isOrderRecettePayment=model.isOrderRecettePayment,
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