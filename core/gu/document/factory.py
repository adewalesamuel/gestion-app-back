import dateutil
from datetime import datetime

from ....models.gu.document import GU_Document
from .abstraction import IDocumentFactory
from .entity import DocumentEntity

class DocumentFactory(IDocumentFactory):
	def __int__(self):
		pass

	def entity_to_model(self, document: DocumentEntity) -> GU_Document:
		return Document(
			id=document.id,
			demandestep_id=document.demandestep_id,
			name=document.name,
			code=document.code,
			description=document.description,
			actor=document.actor,
			file=document.file,
			extention=document.extention,
			required=document.required,
			applicable=document.applicable,
			nonApplicable=document.nonApplicable,
			created_at=self.parse_str_to_date(document.created_at),
			updated_at=self.parse_str_to_date(document.updated_at),
			deleted_at=self.parse_str_to_date(document.deleted_at),
		)

	def model_to_entity(self, model: GU_Document) -> DocumentEntity:
		return DocumentEntity(
			id=model.id,
			demandestep_id=model.demandestep_id,
			name=model.name,
			code=model.code,
			description=model.description,
			actor=model.actor,
			file=model.file,
			extention=model.extention,
			required=model.required,
			applicable=model.applicable,
			nonApplicable=model.nonApplicable,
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