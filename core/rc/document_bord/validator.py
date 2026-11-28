from typing import Any

from ....schemas.rc.document_bord import DocumentBordSchema
from .abstraction import IDocumentBordValidator
from .entity import DocumentBordEntity

class DocumentBordValidator(IDocumentBordValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DocumentBordSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DocumentBordEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		document_bord = DocumentBordEntity(
			id=None,
			typeDocument=data_to_dict.get('typeDocument', None),
			numeroDocument=data_to_dict.get('numeroDocument', None),
			dateEmission=data_to_dict.get('dateEmission', None),
			dateExpiration=data_to_dict.get('dateExpiration', None),
			organismeEmetteur=data_to_dict.get('organismeEmetteur', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return document_bord