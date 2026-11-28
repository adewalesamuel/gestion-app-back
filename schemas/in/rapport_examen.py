from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.rapport_examen import RapportExamen

class RapportExamenSchema(SQLAlchemySchema):
	class Meta:
		model = RapportExamen
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	examen_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	utilisateur_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_rapport = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	url_document = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
