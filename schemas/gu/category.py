from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.category import Category

class CategorySchema(SQLAlchemySchema):
	class Meta:
		model = Category
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	category_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	categoryname = auto_field(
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
