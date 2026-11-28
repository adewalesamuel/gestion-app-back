from typing import Any

from ....schemas.rc.document import DocumentSchema
from .abstraction import IDocumentValidator
from .entity import DocumentEntity

class DocumentValidator(IDocumentValidator):
	def __init__(self, session: Any):
		self.session = session
		self.schema = DocumentSchema

	def validate(
		self, data: Any, partial: bool = False
	) -> DocumentEntity:
		data_to_dict = dict(data)
		self.schema().load(
			data=data,
			session=self.session,
			partial=partial
		)
		document = DocumentEntity(
			id=None,
			nom=data_to_dict.get('nom', None),
			description=data_to_dict.get('description', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return document