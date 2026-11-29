from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.um.document import UM_Document

class DocumentSchema(SQLAlchemySchema):
	class Meta:
		model = UM_Document
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	profile_id = auto_field(required=True)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	number = auto_field(required=True)
	expired_at = auto_field(required=True)
	doc_link = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
