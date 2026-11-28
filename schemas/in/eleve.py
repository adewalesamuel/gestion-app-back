from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.eleve import Eleve

class EleveSchema(SQLAlchemySchema):
	class Meta:
		model = Eleve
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
	date_naissance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	genre = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
