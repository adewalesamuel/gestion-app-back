from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.document_bord import DocumentBord

class DocumentBordSchema(SQLAlchemySchema):
	class Meta:
		model = DocumentBord
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	typeDocument = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	numeroDocument = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateEmission = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	dateExpiration = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	organismeEmetteur = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
