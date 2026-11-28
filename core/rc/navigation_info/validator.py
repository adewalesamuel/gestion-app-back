from typing import Any

from ....schemas.rc.navigation_info import NavigationInfoSchema
from .abstraction import INavigationInfoValidator
from .entity import NavigationInfoEntity

class NavigationInfoValidator(INavigationInfoValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = NavigationInfoSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> NavigationInfoEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		navigation_info = NavigationInfoEntity(
			id=None,
			zoneNavigation=data_to_dict.get('zoneNavigation', None),
			distanceCote=data_to_dict.get('distanceCote', None),
			nombrePassagersMax=data_to_dict.get('nombrePassagersMax', None),
			navigationNuit=data_to_dict.get('navigationNuit', None),
			navigationMauvaisTemps=data_to_dict.get('navigationMauvaisTemps', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return navigation_info