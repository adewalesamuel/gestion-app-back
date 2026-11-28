from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.navire import Navire

class NavireSchema(SQLAlchemySchema):
	class Meta:
		model = Navire
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	client_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	nom = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	pavilion = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	imo = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
