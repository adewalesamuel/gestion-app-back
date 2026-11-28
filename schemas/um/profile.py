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
	user_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	lastname = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	firstname = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	birthdate = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	email = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nationality = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	activity = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	country = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	city = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	town = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	street = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	district = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	building = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	floor = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	door = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
