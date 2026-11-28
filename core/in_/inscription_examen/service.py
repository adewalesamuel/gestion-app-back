from werkzeug.exceptions import NotFound

from .abstraction import IInscriptionExamenRepository, IInscriptionExamenService
from .entity import InscriptionExamenEntity


class InscriptionExamenService(IInscriptionExamenService):
	def __init__(
			self, 
			repository: IInscriptionExamenRepository
	):
		self.repository = repository
   
	def get_all(self):
		return self.repository.get_all()
	
	def get_paginated(self, page: int, page_size: int):
		return self.repository.get_paginated(page, page_size)
		
	def find_by_id(self, id: int):
		inscription_examen = self.repository.get_by_id(id)
		if inscription_examen is None: raise NotFound('inscription_examen not found')
		return inscription_examen
		
	def save(self, validated: InscriptionExamenEntity):
		return self.repository.save(validated)

	def update(
		self, id: int, validated: InscriptionExamenEntity
	):
		self.find_by_id(id)
		return self.repository.update(id=id, inscription_examen=validated)
	   
	def delete(self, id: int):
		self.find_by_id(id)
		return self.repository.delete(id)