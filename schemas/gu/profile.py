from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.profile import Profile

class ProfileSchema(SQLAlchemySchema):
	class Meta:
		model = Profile
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	profile_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	role = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
