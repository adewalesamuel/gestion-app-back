from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.rc.contact import Contact

class ContactSchema(SQLAlchemySchema):
	class Meta:
		model = Contact
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	valeur = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	principal = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
