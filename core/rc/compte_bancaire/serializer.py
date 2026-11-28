from typing import Any, List

from ....schemas.rc.compte_bancaire import CompteBancaireSchema
from .abstraction import ICompteBancaireFactory, ICompteBancaireSerializer
from .entity import CompteBancaireEntity

class CompteBancaireSerializer(ICompteBancaireSerializer):
	def __init__(self, factory: ICompteBancaireFactory):
		self.schema = CompteBancaireSchema
		self.factory = factory

	def serialize(self, compte_bancaire: CompteBancaireEntity):
		model = self.factory.entity_to_model(compte_bancaire)
		return self.schema().dump(model)

	def serialize_many(
		self, compte_bancaires: List[CompteBancaireEntity]
	) -> Any:
		model_list = map(
			lambda compte_bancaire: self.factory.entity_to_model(compte_bancaire),
			compte_bancaires
		)
		return self.schema(many=True).dump(list(model_list))