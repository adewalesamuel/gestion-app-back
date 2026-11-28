from werkzeug.exceptions import NotFound

from .abstraction import IAccountRoleRepository, IAccountRoleService
from .entity import AccountRoleEntity


class AccountRoleService(IAccountRoleService):
	def __init__(
			self, 
			repository: IAccountRoleRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
	
	def get_all_by_user_id(self, user_id: int):
		return self.repository.get_all_by_user_id(user_id)

	def get_paginated_by_user_id(
		self, user_id: int, page: int, page_size: int
	):
		return (
			self.repository.get_paginated_by_user_id(
				user_id, page, page_size
			)
		)
		
	def find_by_id(self, id: int):
		account_role = self.repository.get_by_id(id)
		if account_role is None: raise NotFound('account_role not found')
		return account_role
	
	def find_by_user_id(self, id: int | None, user_id: int):
		if id is None: raise NotFound('account_role not found')
		account_role = self.repository.get_by_user_id(id=id, user_id=user_id)
		if account_role is None: raise NotFound('account_role not found')
		return account_role
		
	def save(self, validated: AccountRoleEntity):
		return self.repository.save(validated)
		
	def save_by_user_id(
		self, validated: AccountRoleEntity, user_id: int
	):
		validated.user_id = user_id
		return self.repository.save(validated)

	def update(
		self, id: int, validated: AccountRoleEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, account_role=validated)
		
	def update_by_user_id(
		self, id: int, validated: AccountRoleEntity, user_id: int
	):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.update(id=id, account_role=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)
		
	def delete_by_user_id(self, id: int, user_id):
		self.find_by_user_id(id=id, user_id=user_id)
		return self.repository.delete(id)