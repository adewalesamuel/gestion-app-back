from abc import ABC, abstractmethod
from typing import Any, List

from ....models.um.company_info import CompanyInfo
from .entity import CompanyInfoEntity

class ICompanyInfoFactory(ABC):
	@abstractmethod
	def entity_to_model(self, company_info: CompanyInfoEntity) -> CompanyInfo: ...
	
	@abstractmethod
	def model_to_entity(self, model: CompanyInfo) -> CompanyInfoEntity: ...

	
class ICompanyInfoValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> CompanyInfoEntity: ...


class ICompanyInfoSerializer(ABC):
	@abstractmethod
	def serialize(self, company_info: CompanyInfoEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, company_infos: List[CompanyInfoEntity]
	) -> Any: ...

	
class ICompanyInfoRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[CompanyInfoEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompanyInfoEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> CompanyInfoEntity | None: ...
	
	@abstractmethod
	def save(self, company_info: CompanyInfoEntity) -> CompanyInfoEntity: ...

	@abstractmethod
	def update(self, id: int, company_info: CompanyInfoEntity) -> CompanyInfoEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CompanyInfoEntity: ...


class ICompanyInfoService(ABC):
	@abstractmethod
	def get_all(self,) -> List[CompanyInfoEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompanyInfoEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> CompanyInfoEntity: ...

	@abstractmethod
	def save(self, validated: CompanyInfoEntity) -> CompanyInfoEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: CompanyInfoEntity
	) -> CompanyInfoEntity: ...

	@abstractmethod
	def delete(self, id: int) -> CompanyInfoEntity: ...