import dateutil
from datetime import datetime

from ....models.rc.navigation_info import NavigationInfo
from .abstraction import INavigationInfoFactory
from .entity import NavigationInfoEntity

class NavigationInfoFactory(INavigationInfoFactory):
	def __int__(self):
		pass

	def entity_to_model(self, navigation_info: NavigationInfoEntity) -> NavigationInfo:
		return NavigationInfo(
			id=navigation_info.id,
			zoneNavigation=navigation_info.zoneNavigation,
			distanceCote=navigation_info.distanceCote,
			nombrePassagersMax=navigation_info.nombrePassagersMax,
			navigationNuit=navigation_info.navigationNuit,
			navigationMauvaisTemps=navigation_info.navigationMauvaisTemps,
			created_at=self.parse_str_to_date(navigation_info.created_at),
			updated_at=self.parse_str_to_date(navigation_info.updated_at),
			deleted_at=self.parse_str_to_date(navigation_info.deleted_at),
		)

	def model_to_entity(self, model: NavigationInfo) -> NavigationInfoEntity:
		return NavigationInfoEntity(
			id=model.id,
			zoneNavigation=model.zoneNavigation,
			distanceCote=model.distanceCote,
			nombrePassagersMax=model.nombrePassagersMax,
			navigationNuit=model.navigationNuit,
			navigationMauvaisTemps=model.navigationMauvaisTemps,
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