from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.visite import Visite

class VisiteSchema(SQLAlchemySchema):
	class Meta:
		model = Visite
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	demande_visite_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	navire_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	date_visite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	motif = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
