from marshmallow import (
	Schema, 
	fields, 
	validate, 
	validates_schema, 
	ValidationError, 
	EXCLUDE
)
from marshmallow_sqlalchemy import SQLAlchemySchema, auto_field
from ..models.non_conformite import NonConformite

class NonConformiteSchema(SQLAlchemySchema):
	class Meta:
		model = NonConformite
		load_instance = True
		unknown = EXCLUDE

	id = auto_field(dump_only=True)
	rapport_visite_id = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	description = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	gravite = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	mesure_corretive = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	statut = auto_field(
		validate=validate.Length(max=225),
		required=True
	)
	created_at = auto_field(dump_only=True)
	updated_at = auto_field(dump_only=True)
