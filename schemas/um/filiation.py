from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.um.filiation import Filiation

class FiliationSchema(SQLAlchemySchema):
	class Meta:
		model = Filiation
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	profile_id = auto_field(required=True)
	fullname = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	parent = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
