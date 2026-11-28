from werkzeug.exceptions import NotFound

from .abstraction import IPieceJointeRepository, IPieceJointeService
from .entity import PieceJointeEntity


class PieceJointeService(IPieceJointeService):
	def __init__(
			self, 
			repository: IPieceJointeRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		piece_jointe = self.repository.get_by_id(id)
		if piece_jointe is None: raise NotFound('piece_jointe not found')
		return piece_jointe
		
	def save(self, validated: PieceJointeEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: PieceJointeEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, piece_jointe=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)