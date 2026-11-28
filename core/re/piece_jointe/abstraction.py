from abc import ABC, abstractmethod
from typing import Any, List

from ....models.re.piece_jointe import PieceJointe
from .entity import PieceJointeEntity

class IPieceJointeFactory(ABC):
	@abstractmethod
	def entity_to_model(self, piece_jointe: PieceJointeEntity) -> PieceJointe: ...
	
	@abstractmethod
	def model_to_entity(self, model: PieceJointe) -> PieceJointeEntity: ...

	
class IPieceJointeValidator(ABC):
	@abstractmethod
	def validate(
		self, data: Any, partial: bool
	) -> PieceJointeEntity: ...


class IPieceJointeSerializer(ABC):
	@abstractmethod
	def serialize(self, piece_jointe: PieceJointeEntity) -> Any : ...

	@abstractmethod
	def serialize_many(
		self, piece_jointes: List[PieceJointeEntity]
	) -> Any: ...

	
class IPieceJointeRepository(ABC):
	@abstractmethod
	def get_all(self) -> List[PieceJointeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PieceJointeEntity], dict[str, Any]]: ...
	 
	@abstractmethod
	def get_by_id(self, id: int) -> PieceJointeEntity | None: ...
	
	@abstractmethod
	def save(self, piece_jointe: PieceJointeEntity) -> PieceJointeEntity: ...

	@abstractmethod
	def update(self, id: int, piece_jointe: PieceJointeEntity) -> PieceJointeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PieceJointeEntity: ...


class IPieceJointeService(ABC):
	@abstractmethod
	def get_all(self,) -> List[PieceJointeEntity]: ...

	@abstractmethod
	def get_paginated(
		self, page: int, page_size: int
	) -> tuple[List[PieceJointeEntity], dict[str, Any]]: ...
	
	@abstractmethod
	def find_by_id(self, id: int) -> PieceJointeEntity: ...

	@abstractmethod
	def save(self, validated: PieceJointeEntity) -> PieceJointeEntity: ...

	@abstractmethod
	def update(
		self, id: int, validated: PieceJointeEntity
	) -> PieceJointeEntity: ...

	@abstractmethod
	def delete(self, id: int) -> PieceJointeEntity: ...