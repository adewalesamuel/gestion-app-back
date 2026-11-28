from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.rapport_controle import RapportControle

class RapportControleSchema(SQLAlchemySchema):
	class Meta:
		model = RapportControle
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	controle_id = auto_field(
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
	observations = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	url_document = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
