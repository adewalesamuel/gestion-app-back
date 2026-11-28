from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.um.company_info import CompanyInfo
from .abstraction import ICompanyInfoFactory, ICompanyInfoRepository
from .entity import CompanyInfoEntity

class CompanyInfoRepository(ICompanyInfoRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: ICompanyInfoFactory
	):
		self.model = CompanyInfo
		self.session = session
		self.factory = factory

	def get_all(self) -> List[CompanyInfoEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		company_infos = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(company_infos)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[CompanyInfoEntity], dict[str, Any]]:
		query = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
		)
		total = query.count()
		models = (
			query.order_by(self.model.created_at.desc())
			.offset((page - 1) * page_size)
			.limit(page_size)
			.all()
		)
		company_infos =  company_infos = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		company_info_list = list(company_infos)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(company_info_list[:]),
			'total': total,
		}

		return (
			company_info_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> CompanyInfoEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		company_info = self.factory.model_to_entity(model)
		return company_info
	
	def save(self, company_info: CompanyInfoEntity) -> CompanyInfoEntity:
		model = self.model()
		
		model.account_id = company_info.account_id or model.account_id
		model.name = company_info.name or model.name
		model.email = company_info.email or model.email
		model.city = company_info.city or model.city
		model.town = company_info.town or model.town
		model.street = company_info.street or model.street
		model.building = company_info.building or model.building
		model.floor = company_info.floor or model.floor
		model.door = company_info.door or model.door
		model.district = company_info.district or model.district
		
		self.session.add(model)
		self.session.commit()

		company_info = self.factory.model_to_entity(model)

		return company_info

	def update(self, id: int, company_info: CompanyInfoEntity) -> CompanyInfoEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return company_info
		
		model.account_id = company_info.account_id or model.account_id
		model.name = company_info.name or model.name
		model.email = company_info.email or model.email
		model.city = company_info.city or model.city
		model.town = company_info.town or model.town
		model.street = company_info.street or model.street
		model.building = company_info.building or model.building
		model.floor = company_info.floor or model.floor
		model.door = company_info.door or model.door
		model.district = company_info.district or model.district
		
		self.session.commit()

		company_info = self.factory.model_to_entity(model)

		return company_info

	def delete(self, id: int) -> CompanyInfoEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		company_info = self.factory.model_to_entity(model)

		if model is None: return company_info

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return company_info