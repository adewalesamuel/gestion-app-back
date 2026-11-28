import dateutil
from datetime import datetime

from ....models.rc.document_bord import DocumentBord
from .abstraction import IDocumentBordFactory
from .entity import DocumentBordEntity

class DocumentBordFactory(IDocumentBordFactory):
	def __int__(self):
		pass

	def entity_to_model(self, document_bord: DocumentBordEntity) -> DocumentBord:
		return DocumentBord(
			id=document_bord.id,
			typeDocument=document_bord.typeDocument,
			numeroDocument=document_bord.numeroDocument,
			dateEmission=document_bord.dateEmission,
			dateExpiration=document_bord.dateExpiration,
			organismeEmetteur=document_bord.organismeEmetteur,
			created_at=self.parse_str_to_date(document_bord.created_at),
			updated_at=self.parse_str_to_date(document_bord.updated_at),
			deleted_at=self.parse_str_to_date(document_bord.deleted_at),
		)

	def model_to_entity(self, model: DocumentBord) -> DocumentBordEntity:
		return DocumentBordEntity(
			id=model.id,
			typeDocument=model.typeDocument,
			numeroDocument=model.numeroDocument,
			dateEmission=model.dateEmission,
			dateExpiration=model.dateExpiration,
			organismeEmetteur=model.organismeEmetteur,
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