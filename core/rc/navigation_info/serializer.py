from typing import Any, List

from ....schemas.rc.navigation_info import NavigationInfoSchema
from .abstraction import INavigationInfoFactory, INavigationInfoSerializer
from .entity import NavigationInfoEntity

class NavigationInfoSerializer(INavigationInfoSerializer):
	def __init__(self, factory: INavigationInfoFactory):
		self.schema = NavigationInfoSchema
		self.factory = factory

	def serialize(self, navigation_info: NavigationInfoEntity):
		model = self.factory.entity_to_model(navigation_info)
		return self.schema().dump(model)

	def serialize_many(
		self, navigation_infos: List[NavigationInfoEntity]
	) -> Any:
		model_list = map(
			lambda navigation_info: self.factory.entity_to_model(navigation_info),
			navigation_infos
		)
		return self.schema(many=True).dump(list(model_list))