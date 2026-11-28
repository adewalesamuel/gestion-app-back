from typing import Any

from ....schemas.rc.caracteristiques import CaracteristiquesSchema
from .abstraction import ICaracteristiquesValidator
from .entity import CaracteristiquesEntity

class CaracteristiquesValidator(ICaracteristiquesValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CaracteristiquesSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CaracteristiquesEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		caracteristiques = CaracteristiquesEntity(
			id=None,
			longueurHorstTout=data_to_dict.get('longueurHorstTout', None),
			largeurHorsTout=data_to_dict.get('largeurHorsTout', None),
			tirantEau=data_to_dict.get('tirantEau', None),
			tonnageBrut=data_to_dict.get('tonnageBrut', None),
			tonnageNet=data_to_dict.get('tonnageNet', None),
			puissanceMoteur=data_to_dict.get('puissanceMoteur', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return caracteristiques