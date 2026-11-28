from typing import Any

from ....schemas.um.company_info import CompanyInfoSchema
from .abstraction import ICompanyInfoValidator
from .entity import CompanyInfoEntity

class CompanyInfoValidator(ICompanyInfoValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = CompanyInfoSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> CompanyInfoEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		company_info = CompanyInfoEntity(
			id=None,
			account_id=data_to_dict.get('account_id', None),
			name=data_to_dict.get('name', None),
			email=data_to_dict.get('email', None),
			city=data_to_dict.get('city', None),
			town=data_to_dict.get('town', None),
			street=data_to_dict.get('street', None),
			building=data_to_dict.get('building', None),
			floor=data_to_dict.get('floor', None),
			door=data_to_dict.get('door', None),
			district=data_to_dict.get('district', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return company_info