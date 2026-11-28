from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.classification import Classification

class ClassificationSchema(SQLAlchemySchema):
	class Meta:
		model = Classification
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	classification_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	libelle = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
