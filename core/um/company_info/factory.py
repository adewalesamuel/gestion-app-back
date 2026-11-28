import dateutil
from datetime import datetime

from ....models.um.company_info import CompanyInfo
from .abstraction import ICompanyInfoFactory
from .entity import CompanyInfoEntity

class CompanyInfoFactory(ICompanyInfoFactory):
	def __int__(self):
		pass

	def entity_to_model(self, company_info: CompanyInfoEntity) -> CompanyInfo:
		return CompanyInfo(
			id=company_info.id,
			account_id=company_info.account_id,
			name=company_info.name,
			email=company_info.email,
			city=company_info.city,
			town=company_info.town,
			street=company_info.street,
			building=company_info.building,
			floor=company_info.floor,
			door=company_info.door,
			district=company_info.district,
			created_at=self.parse_str_to_date(company_info.created_at),
			updated_at=self.parse_str_to_date(company_info.updated_at),
			deleted_at=self.parse_str_to_date(company_info.deleted_at),
		)

	def model_to_entity(self, model: CompanyInfo) -> CompanyInfoEntity:
		return CompanyInfoEntity(
			id=model.id,
			account_id=model.account_id,
			name=model.name,
			email=model.email,
			city=model.city,
			town=model.town,
			street=model.street,
			building=model.building,
			floor=model.floor,
			door=model.door,
			district=model.district,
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