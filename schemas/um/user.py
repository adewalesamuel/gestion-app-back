from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.user import User

class UserSchema(SQLAlchemySchema):
	class Meta:
		model = User
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	username = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	full_name = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	email = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	passowrd = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	status = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	metadata = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
