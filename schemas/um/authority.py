from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ...models.um.authority import Authority

class AuthoritySchema(SQLAlchemySchema):
	class Meta:
		model = Authority
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	user_id = auto_field(required=True)
	name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(required=False)
	permissions = auto_field(required=True)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
