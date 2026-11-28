from typing import Any, List
from math import ceil
from datetime import datetime, timezone
from sqlalchemy.orm import scoped_session, Session

from ....models.rc.navigation_info import NavigationInfo
from .abstraction import INavigationInfoFactory, INavigationInfoRepository
from .entity import NavigationInfoEntity

class NavigationInfoRepository(INavigationInfoRepository):
	def __init__(
		self, 
		session: scoped_session[Session],
		factory: INavigationInfoFactory
	):
		self.model = NavigationInfo
		self.session = session
		self.factory = factory

	def get_all(self) -> List[NavigationInfoEntity]:
		models = (
			self.session.query(self.model)
			.filter(self.model.deleted_at.is_(None))
			.order_by(self.model.created_at.desc())
			.all()
		)
		navigation_infos = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)

		return list(navigation_infos)

	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[NavigationInfoEntity], dict[str, Any]]:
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
		navigation_infos =  navigation_infos = map(
			lambda model: (
				self.factory.model_to_entity(model)
			), 
			models
		)
		navigation_info_list = list(navigation_infos)
		meta_data = {
			'current_page': page,
			'last_page': max(1, ceil(total / page_size)),
			'per_page': page_size,
			'current_length': len(navigation_info_list[:]),
			'total': total,
		}

		return (
			navigation_info_list, 
			meta_data
		)
	
	def get_by_id(self, id: int) -> NavigationInfoEntity | None:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None),
			).first()
		)

		if model is None: return None
		navigation_info = self.factory.model_to_entity(model)
		return navigation_info
	
	def save(self, navigation_info: NavigationInfoEntity) -> NavigationInfoEntity:
		model = self.model()
		
		model.zoneNavigation = navigation_info.zoneNavigation or model.zoneNavigation
		model.distanceCote = navigation_info.distanceCote or model.distanceCote
		model.nombrePassagersMax = navigation_info.nombrePassagersMax or model.nombrePassagersMax
		model.navigationNuit = navigation_info.navigationNuit or model.navigationNuit
		model.navigationMauvaisTemps = navigation_info.navigationMauvaisTemps or model.navigationMauvaisTemps
		
		self.session.add(model)
		self.session.commit()

		navigation_info = self.factory.model_to_entity(model)

		return navigation_info

	def update(self, id: int, navigation_info: NavigationInfoEntity) -> NavigationInfoEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			)
			.first()
		)

		if model is None: return navigation_info
		
		model.zoneNavigation = navigation_info.zoneNavigation or model.zoneNavigation
		model.distanceCote = navigation_info.distanceCote or model.distanceCote
		model.nombrePassagersMax = navigation_info.nombrePassagersMax or model.nombrePassagersMax
		model.navigationNuit = navigation_info.navigationNuit or model.navigationNuit
		model.navigationMauvaisTemps = navigation_info.navigationMauvaisTemps or model.navigationMauvaisTemps
		
		self.session.commit()

		navigation_info = self.factory.model_to_entity(model)

		return navigation_info

	def delete(self, id: int) -> NavigationInfoEntity:
		model = (
			self.session.query(self.model)
			.filter(
				self.model.id == id,
				self.model.deleted_at.is_(None)
			).first()
		)
		navigation_info = self.factory.model_to_entity(model)

		if model is None: return navigation_info

		model.deleted_at = datetime.now(timezone.utc)
		self.session.commit()

		return navigation_info