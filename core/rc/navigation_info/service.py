from werkzeug.exceptions import NotFound

from .abstraction import INavigationInfoRepository, INavigationInfoService
from .entity import NavigationInfoEntity


class NavigationInfoService(INavigationInfoService):
	def __init__(
			self, 
			repository: INavigationInfoRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		navigation_info = self.repository.get_by_id(id)
		if navigation_info is None: raise NotFound('navigation_info not found')
		return navigation_info
		
	def save(self, validated: NavigationInfoEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: NavigationInfoEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, navigation_info=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)