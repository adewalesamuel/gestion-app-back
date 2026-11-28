from werkzeug.exceptions import NotFound

from .abstraction import ICompanyInfoRepository, ICompanyInfoService
from .entity import CompanyInfoEntity


class CompanyInfoService(ICompanyInfoService):
	def __init__(
			self, 
			repository: ICompanyInfoRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		company_info = self.repository.get_by_id(id)
		if company_info is None: raise NotFound('company_info not found')
		return company_info
		
	def save(self, validated: CompanyInfoEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: CompanyInfoEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, company_info=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)