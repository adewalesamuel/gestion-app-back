from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.permis import Permis

class PermisSchema(SQLAlchemySchema):
	class Meta:
		model = Permis
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	dossier_permis_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	examen_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	type = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_delivrance = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_expiration = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
