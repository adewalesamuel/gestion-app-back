from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.family import Family

class FamilySchema(SQLAlchemySchema):
	class Meta:
		model = Family
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	family_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	title = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	price = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	code = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	createdby = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	updatedby = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
