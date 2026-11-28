import dateutil
from datetime import datetime

from ....models.in_.non_conformite import NonConformite
from .abstraction import INonConformiteFactory
from .entity import NonConformiteEntity

class NonConformiteFactory(INonConformiteFactory):
	def __int__(self):
		pass

	def entity_to_model(self, non_conformite: NonConformiteEntity) -> NonConformite:
		return NonConformite(
			id=non_conformite.id,
			rapport_visite_id=non_conformite.rapport_visite_id,
			description=non_conformite.description,
			gravite=non_conformite.gravite,
			mesure_corretive=non_conformite.mesure_corretive,
			statut=non_conformite.statut,
			created_at=self.parse_str_to_date(non_conformite.created_at),
			updated_at=self.parse_str_to_date(non_conformite.updated_at),
			deleted_at=self.parse_str_to_date(non_conformite.deleted_at),
		)

	def model_to_entity(self, model: NonConformite) -> NonConformiteEntity:
		return NonConformiteEntity(
			id=model.id,
			rapport_visite_id=model.rapport_visite_id,
			description=model.description,
			gravite=model.gravite,
			mesure_corretive=model.mesure_corretive,
			statut=model.statut,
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