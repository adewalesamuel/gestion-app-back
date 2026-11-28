from typing import Any, List

from ....schemas.rc.document_bord import DocumentBordSchema
from .abstraction import IDocumentBordFactory, IDocumentBordSerializer
from .entity import DocumentBordEntity

class DocumentBordSerializer(IDocumentBordSerializer):
	def __init__(self, factory: IDocumentBordFactory):
		self.schema = DocumentBordSchema
		self.factory = factory

	def serialize(self, document_bord: DocumentBordEntity):
		model = self.factory.entity_to_model(document_bord)
		return self.schema().dump(model)

	def serialize_many(
		self, document_bords: List[DocumentBordEntity]
	) -> Any:
		model_list = map(
			lambda document_bord: self.factory.entity_to_model(document_bord),
			document_bords
		)
		return self.schema(many=True).dump(list(model_list))