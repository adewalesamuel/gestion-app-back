from typing import Any

from ....schemas.gu.document import DocumentSchema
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
			demandestep_id=data_to_dict.get('demandestep_id', None),
			name=data_to_dict.get('name', None),
			code=data_to_dict.get('code', None),
			description=data_to_dict.get('description', None),
			actor=data_to_dict.get('actor', None),
			file=data_to_dict.get('file', None),
			extention=data_to_dict.get('extention', None),
			required=data_to_dict.get('required', None),
			applicable=data_to_dict.get('applicable', None),
			nonApplicable=data_to_dict.get('nonApplicable', None),
			created_at=None,
			updated_at=None,
			deleted_at=None,
		)

		return document