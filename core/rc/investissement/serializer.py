from typing import Any, List

from ....schemas.rc.investissement import InvestissementSchema
from .abstraction import IInvestissementFactory, IInvestissementSerializer
from .entity import InvestissementEntity

class InvestissementSerializer(IInvestissementSerializer):
	def __init__(self, factory: IInvestissementFactory):
		self.schema = InvestissementSchema
		self.factory = factory

	def serialize(self, investissement: InvestissementEntity):
		model = self.factory.entity_to_model(investissement)
		return self.schema().dump(model)

	def serialize_many(
		self, investissements: List[InvestissementEntity]
	) -> Any:
		model_list = map(
			lambda investissement: self.factory.entity_to_model(investissement),
			investissements
		)
		return self.schema(many=True).dump(list(model_list))