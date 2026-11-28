from typing import Any

from ....schemas.um.document import DocumentSchema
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
			profile_id=data_to_dict.get('profile_id', None),
			type=data_to_dict.get('type', None),
			number=data_to_dict.get('number', None),
			expired_at=data_to_dict.get('expired_at', None),
			doc_link=data_to_dict.get('doc_link', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return document