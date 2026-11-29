from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.gu.document import GU_Document

class DocumentSchema(SQLAlchemySchema):
	class Meta:
		model = GU_Document
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demandestep_id = auto_field(required=True)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(required=False)
	actor = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	file = auto_field(required=True)
	extention = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	required = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	applicable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nonApplicable = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
