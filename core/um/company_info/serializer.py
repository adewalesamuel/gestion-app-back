from typing import Any, List

from ....schemas.um.company_info import CompanyInfoSchema
from .abstraction import ICompanyInfoFactory, ICompanyInfoSerializer
from .entity import CompanyInfoEntity

class CompanyInfoSerializer(ICompanyInfoSerializer):
	def __init__(self, factory: ICompanyInfoFactory):
		self.schema = CompanyInfoSchema
		self.factory = factory

	def serialize(self, company_info: CompanyInfoEntity):
		model = self.factory.entity_to_model(company_info)
		return self.schema().dump(model)

	def serialize_many(
		self, company_infos: List[CompanyInfoEntity]
	) -> Any:
		model_list = map(
			lambda company_info: self.factory.entity_to_model(company_info),
			company_infos
		)
		return self.schema(many=True).dump(list(model_list))