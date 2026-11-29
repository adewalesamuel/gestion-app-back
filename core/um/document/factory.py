import dateutil
from datetime import datetime

from ....models.um.document import UM_Document
from .abstraction import IDocumentFactory
from .entity import DocumentEntity

class DocumentFactory(IDocumentFactory):
	def __int__(self):
		pass

	def entity_to_model(self, document: DocumentEntity) -> UM_Document:
		return Document(
			id=document.id,
			profile_id=document.profile_id,
			type=document.type,
			number=document.number,
			expired_at=document.expired_at,
			doc_link=document.doc_link,
			created_at=self.parse_str_to_date(document.created_at),
			updated_at=self.parse_str_to_date(document.updated_at),
			deleted_at=self.parse_str_to_date(document.deleted_at),
		)

	def model_to_entity(self, model: UM_Document) -> DocumentEntity:
		return DocumentEntity(
			id=model.id,
			profile_id=model.profile_id,
			type=model.type,
			number=model.number,
			expired_at=model.expired_at,
			doc_link=model.doc_link,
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