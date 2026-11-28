from typing import Any, List

from ....schemas.gu.document import DocumentSchema
from .abstraction import IDocumentFactory, IDocumentSerializer
from .entity import DocumentEntity

class DocumentSerializer(IDocumentSerializer):
	def __init__(self, factory: IDocumentFactory):
		self.schema = DocumentSchema
		self.factory = factory

	def serialize(self, document: DocumentEntity):
		model = self.factory.entity_to_model(document)
		return self.schema().dump(model)

	def serialize_many(
		self, documents: List[DocumentEntity]
	) -> Any:
		model_list = map(
			lambda document: self.factory.entity_to_model(document),
			documents
		)
		return self.schema(many=True).dump(list(model_list))